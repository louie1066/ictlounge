import io.github.spannm.jackcess.*;
import java.io.File;
import java.nio.file.*;
import java.util.*;

/* Makes a real Access database (.accdb) from a plain text file, with Jackcess (Apache 2.0, github.com/spannm/jackcess). Run by scripts/make_access_practice.py.
   Arguments: the text file, the .accdb to make. Each line of the text file has parts with a tab between them:
     TABLE name | FIELD name type (auto, text, long, number, money, date, yesno) size format description required (1) default rule message list (a;b;c) limit to list (1), and for Access Intermediate also: decimal places, text (a Yes/No field shown as text), and for Access Advanced: input mask. KEY can be two fields with ; between them | KEY field | ROW value value ... (\N is an empty field)
     | LINK table field table field: a relationship with referential integrity, from the primary key to the foreign key. Its line comes after all the tables. */
public class MakeAccess {
    static String name; static List<String[]> fields = new ArrayList<>(); static List<Object[]> rows = new ArrayList<>(); static String key; static List<String[]> links = new ArrayList<>();

    public static void main(String[] a) throws Exception {
        File out = new File(a[1]);
        Files.deleteIfExists(out.toPath());
        try (Database db = new DatabaseBuilder(out).withFileFormat(Database.FileFormat.V2010).create()) {
            for (String line : Files.readAllLines(Paths.get(a[0]))) {
                String[] p = line.split("\t", -1);
                if (p[0].equals("TABLE")) { finish(db); name = p[1]; fields.clear(); rows.clear(); key = null; }
                else if (p[0].equals("FIELD")) { fields.add(Arrays.copyOfRange(p, 1, 15)); }
                else if (p[0].equals("KEY")) { key = p[1]; }
                else if (p[0].equals("LINK")) { links.add(p); }
                else if (p[0].equals("ROW")) {
                    Object[] r = new Object[fields.size()];
                    for (int i = 0; i < r.length; i++) { r[i] = read(fields.get(i)[1], p[i + 1]); }
                    rows.add(r);
                }
            }
            finish(db);
            for (String[] p : links) { new RelationshipBuilder(p[1], p[3]).withReferentialIntegrity().addColumns(p[2], p[4]).toRelationship(db); }
        }
    }

    static Object read(String type, String s) {
        if (type.equals("yesno")) { return s.equals("1"); }
        if (s.equals("\\N")) { return null; }
        switch (type) {
            case "auto": return Integer.valueOf(s);
            case "number": return s.contains(".") ? (Object) Double.valueOf(s) : Integer.valueOf(s);
            case "money": return new java.math.BigDecimal(s);
            case "date": if (s.contains(":")) { return java.time.LocalDate.of(1899, 12, 30).atTime(java.time.LocalTime.parse(s)); }   // a time only
                return java.time.LocalDate.parse(s).atStartOfDay();
            default: return s;
        }
    }

    static void finish(Database db) throws Exception {
        if (name == null) { return; }
        TableBuilder t = new TableBuilder(name);
        for (String[] f : fields) {
            ColumnBuilder c;
            switch (f[1]) {
                case "auto": c = new ColumnBuilder(f[0], DataType.LONG).withAutoNumber(true); break;
                case "number": c = new ColumnBuilder(f[0], f[2].equals("Double") ? DataType.DOUBLE : DataType.LONG); if (!f[3].isEmpty()) { c.withProperty(PropertyMap.FORMAT_PROP, f[3]); } break;
                case "money": c = new ColumnBuilder(f[0], DataType.MONEY).withProperty(PropertyMap.FORMAT_PROP, f[3].isEmpty() ? "Currency" : f[3]); break;
                case "date": c = new ColumnBuilder(f[0], DataType.SHORT_DATE_TIME).withProperty(PropertyMap.FORMAT_PROP, f[3].isEmpty() ? "d-mmm-yyyy" : f[3]); break;
                case "yesno": c = new ColumnBuilder(f[0], DataType.BOOLEAN).withProperty(PropertyMap.FORMAT_PROP, f[3].isEmpty() ? "Yes/No" : f[3]).withProperty("DisplayControl", DataType.INT, (short) ("text".equals(f[12]) ? 109 : 106)); break;   // 106: a tick box. Without it Access shows 0 and -1
                case "long": c = new ColumnBuilder(f[0], DataType.MEMO); break;
                default: c = new ColumnBuilder(f[0], DataType.TEXT).withLengthInUnits(f[2].isEmpty() ? 255 : Integer.parseInt(f[2])).withProperty("ColumnWidth", DataType.INT, (short) 2000);
            }
            if (f[11] != null && !f[11].isEmpty()) { c.withProperty("DecimalPlaces", DataType.BYTE, Byte.valueOf(f[11])); }
            if (!f[4].isEmpty()) { c.withProperty(PropertyMap.DESCRIPTION_PROP, f[4]); }
            if (f[5].equals("1")) { c.withProperty(PropertyMap.REQUIRED_PROP, true); }
            if (!f[6].isEmpty()) { c.withProperty(PropertyMap.DEFAULT_VALUE_PROP, f[1].equals("text") ? '"' + f[6] + '"' : f[6]); }
            if (!f[7].isEmpty()) { c.withProperty(PropertyMap.VALIDATION_RULE_PROP, f[7]); }
            if (!f[8].isEmpty()) { c.withProperty(PropertyMap.VALIDATION_TEXT_PROP, f[8]); }
            if (!f[9].isEmpty()) {   // a drop-down list, as the Lookup Wizard makes it. 111: a combo box
                c.withProperty("DisplayControl", DataType.INT, (short) 111).withProperty("RowSourceType", DataType.TEXT, "Value List").withProperty("RowSource", DataType.MEMO, '"' + f[9].replace(";", "\";\"") + '"')
                 .withProperty("BoundColumn", DataType.INT, (short) 1).withProperty("ColumnCount", DataType.INT, (short) 1).withProperty("ListRows", DataType.INT, (short) 16).withProperty("LimitToList", DataType.BOOLEAN, f[10].equals("1"));
            }
            if (f[13] != null && !f[13].isEmpty()) { c.withProperty("InputMask", DataType.TEXT, f[13]); }   // Access Advanced
            t.addColumn(c);
        }
        if (key != null) { t.addIndex(new IndexBuilder(IndexBuilder.PRIMARY_KEY_NAME).withColumns(key.split(";")).withPrimaryKey()); }
        Table table = t.toTable(db);
        table.setAllowAutoNumberInsert(true);   // the numbers in the file are kept, gaps too
        for (Object[] r : rows) { table.addRow(r.clone()); }
    }
}
