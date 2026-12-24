"""Builds content/access-course/notes-9.json (Access Basic, Section 9 notes). Run: python3 scripts/make_access_notes9.py
Each practice task has a starting database, "do" (the steps, as in a lesson's solution) and the finished tables, relationship and queries; scripts/test_access_tasks.js compares them."""
import json

from make_access_section1 import PC, img, table
from make_access_section9 import MANY, QRY, REL, REM, RULE, SIZE, T, TWO


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, explain, do, solution):
    return {"level": level, "title": title, "task": html, "starter": starter, "explain": explain, "do": do, "solution": solution}


TF = [["TeamID", "auto"], ["TeamName", "text"], ["Coach", "text"]]
TEAMS = [[1, "Red Foxes", "Ms Grant"], [2, "Blue Owls", "Mr Diaz"], [3, "Green Frogs", "Ms Patel"], [4, "White Bears", "Mr Stone"]]
PF = [["PlayerID", "auto"], ["PlayerName", "text"], ["TeamID", "number"], ["ShirtNumber", "number"]]
PLAYERS = [[1, "Ali", 1, 7], [2, "Bea", 2, 4], [3, "Carl", 1, 10], [4, "Dana", 3, 1], [5, "Emil", 2, 9], [6, "Fay", 1, 3], [7, "Gus", 3, 8]]
LINK = ["Teams", "TeamID", "Players", "TeamID"]
BF = [["PlayerID", "auto"], ["PlayerName", "text"], ["TeamName", "text"], ["Coach", "text"]]


def changed(rows, n, at, v):
    return [[v if (r[0], i) == (n, at) else x for i, x in enumerate(r)] for r in rows]


def teams(rows=TEAMS):
    return table("Teams", TF, *rows)


def players(rows=PLAYERS, fields=PF, **kw):
    return table("Players", fields, *rows, **kw)


def club(*tables, on=None, **kw):   # a sports club. on: as in two() in make_access_section9.py
    return {"file": "sports-club", "tables": list(tables or (teams(), players())), "relate": ["Teams", "Players"], **({} if on is None else {"relations": [LINK + [True] * on]}), "open": "", **kw}


def plain(*tables, **kw):
    return {"file": "sports-club", "tables": list(tables), **kw}


def one_table(change=None):
    names = {t[0]: t for t in TEAMS}
    rows = [[p[0], p[1], names[p[2]][1], names[p[2]][2]] for p in PLAYERS]
    for n, v in (change or {}).items():
        rows[n - 1][3] = v
    return table("PlayerList", BF, *rows)


def q(name, *grid, of=("Teams", "Players"), **kw):
    return {"name": name, "of": list(of), "grid": [list(g) for g in grid], **kw}


P = {"table": "Players"}
C = []
C.append({
    "id": "why-one-big-table-causes-problems", "lesson": "why-one-big-table-causes-problems", "title": "Why one big table causes problems",
    "intro": "<p>In one big table, you often type the same fact again and again. That is <strong>repeated data</strong>. It takes time, and it takes space.</p><p>Worse: if you change the fact in one record and forget the others, the data does not agree any more. Nobody knows which record is right.</p><p>These notes use a sports club with teams and players.</p>",
    "terms": terms("Repeated data", "Inconsistent data"),
    "steps": ["Look for facts that are there more than once, such as the coach of a team.", "Ask: what is this fact about? The coach is a fact about the team, not about the player.", "Put the facts about teams in one table and the facts about players in another."],
    "access": TWO, "images": [img("repeated-data-in-one-table"), img("facts-that-do-not-agree")],
    "example": {"title": "A team gets a new coach", "intro": "<p>Ms Grant leaves. <strong>Ms Young</strong> is the new coach of the <strong>Red Foxes</strong>. Change this in <strong>PlayerList</strong>, and then in <strong>Teams</strong>. Which one is less work?</p>", "base": plain(one_table(), teams()),
                "explain": ["In PlayerList, you change 3 records: Ali, Carl and Fay.", "In Teams, you change 1 record.", "In a club with 20 players in each team, you would change 20 records or 1."]},
    "mistakes": [{"wrong": "One table for teams and players", "why": "The coach is typed again for each player.", "right": "A table for teams and a table for players"}, {"wrong": "Changing only the first record", "why": "The other records still have the old fact.", "right": "Keep the fact in one place, so there is only one record to change"}],
    "practice": [
        task("Easy", "Two coaches for one team", "<p>In this big table, one player of the <strong>Blue Owls</strong> has a different coach from the other. The right coach is <strong>Mr Diaz</strong>. Mend the record.</p>", plain(one_table({5: "Mr Dias"})), "<p>Emil had Mr Dias, with an s. Both players of the Blue Owls have Mr Diaz now.</p>", ["Record 5 (Emil): Coach = Mr Diaz"], plain(one_table())),
        task("Medium", "The right table", "<p>The club has two tables. The new coach of the <strong>Green Frogs</strong> is <strong>Mr Lane</strong>. <strong>Gus</strong> has a new shirt with the number <strong>12</strong>. Change each fact in the right table.</p>", plain(teams(), players()), "<p>The coach is a fact about a team. The shirt number is a fact about a player. You change one record in each table.</p>", ["Record 3 (Green Frogs): Coach = Mr Lane", "[Open Players]", "Record 7 (Gus): ShirtNumber = 12"], plain(teams(changed(TEAMS, 3, 2, "Mr Lane")), players(changed(PLAYERS, 7, 3, 12))))],
    "remember": REM[1]})
C.append({
    "id": "primary-key-and-foreign-key", "lesson": "primary-key-and-foreign-key", "title": "Primary key and foreign key",
    "intro": "<p>The <strong>primary key</strong> is different in every record of its own table. In Teams it is TeamID.</p><p>A <strong>foreign key</strong> holds that same number in another table. In Players, the field TeamID says which team each player is in.</p>",
    "terms": terms("Foreign key", "Long Integer"),
    "steps": ["Find the primary key of the first table. It is often an AutoNumber.", "Add a field to the second table for this number.", "Choose the data type <strong>Number</strong>, with the Field Size <strong>Long Integer</strong>.", "Save the design, and type the right number in each record."],
    "access": SIZE, "images": [img("a-foreign-key-points-to-a-record"), img("the-two-keys-must-match")],
    "example": {"title": "Which team is Dana in?", "intro": "<p>Find <strong>Dana</strong> in Players. Look at her TeamID. Then open Teams and find that number.</p>", "base": plain(players(), teams()),
                "explain": ["Dana has the TeamID 3.", "In Teams, number 3 is the Green Frogs.", "Her PlayerID is 4. That is her own number, not the number of her team."]},
    "mistakes": [{"wrong": "A foreign key with the type AutoNumber", "why": "Access makes the numbers 1, 2, 3, and you cannot choose the team.", "right": "Number, Long Integer"}, {"wrong": "Mixing up PlayerID and TeamID", "why": "Each table has its own primary key.", "right": "The foreign key has the number from the other table"}],
    "practice": [
        task("Easy", "Fay moves to a different team", "<p><strong>Fay</strong> moves to the <strong>Blue Owls</strong>. Change her foreign key.</p>", plain(players(), teams()), "<p>The Blue Owls are number 2 in Teams. Fay is record 6 in Players.</p>", ["Record 6 (Fay): TeamID = 2"], plain(players(changed(PLAYERS, 6, 2, 2)), teams())),
        task("Medium", "Where is the foreign key?", "<p>This table Players has no foreign key. In Design View, add the field <strong>TeamID</strong>, a <strong>Number</strong>. Save the table. Then type the numbers: <strong>Ali</strong> plays for the Red Foxes and <strong>Bea</strong> for the Blue Owls.</p>", plain(players([[1, "Ali"], [2, "Bea"]], PF[:2]), teams(), design=True), "<p>Ali gets 1 and Bea gets 2. A new Number field has the size Long Integer already.</p>", ["[Open Players in Design View]", "New field: Field Name = TeamID, Data Type = Number", "[Save Players]", "[Go to Datasheet View]", "Record 1 (Ali): TeamID = 1", "Record 2 (Bea): TeamID = 2"], plain(players([[1, "Ali", 1], [2, "Bea", 2]], PF[:3]), teams()))],
    "remember": REM[2]})
C.append({
    "id": "one-to-many", "lesson": "one-to-many", "title": "One to many",
    "intro": "<p>One team has many players, but each player is in only one team. This is a <strong>one to many</strong> relationship.</p><p>Teams is the \u201cone\u201d side, and Players is the \u201cmany\u201d side. The foreign key goes on the many side.</p>",
    "terms": terms("Relationship", "One to many"),
    "steps": ["Say it in words, both ways: one team has many players. One player has one team.", "The word \u201cmany\u201d shows you the many side.", "Put the foreign key in that table."],
    "access": MANY, "images": [img("one-animal-many-visits"), img("where-the-foreign-key-goes")],
    "example": {"title": "Count the players", "intro": "<p>Sort <strong>Players</strong> by <strong>TeamID</strong>, Ascending. How many players does each team have?</p>", "base": plain(players(), teams(), sort=True),
                "explain": ["Team 1 has 3 players, and teams 2 and 3 have 2 players each.", "Team 4, the White Bears, has no players yet. That is fine.", "In Teams, each number is there only once."]},
    "mistakes": [{"wrong": "Fields such as Player1, Player2 and Player3 in Teams", "why": "A big team does not fit, and a small team has empty boxes.", "right": "A record for each player in the table Players"}, {"wrong": "The foreign key PlayerID in Teams", "why": "Then a team can have only one player.", "right": "The foreign key TeamID in Players"}],
    "practice": [
        task("Easy", "Two new players", "<p>The <strong>White Bears</strong> get their first two players: <strong>Hana</strong>, shirt <strong>5</strong>, and <strong>Ian</strong>, shirt <strong>11</strong>. Add them to Players.</p>", plain(players(), teams()), "<p>Both players have the TeamID 4. The same foreign key can be there many times.</p>", ["New record: PlayerName = Hana, TeamID = 4, ShirtNumber = 5", "New record: PlayerName = Ian, TeamID = 4, ShirtNumber = 11"], plain(players(PLAYERS + [[8, "Hana", 4, 5], [9, "Ian", 4, 11]]), teams())),
        task("Medium", "A new team", "<p>Add the team <strong>Gold Lions</strong> with the coach <strong>Ms Reed</strong>. Then add its first player, <strong>Jo</strong>, with shirt <strong>2</strong>.</p>", plain(teams(), players()), "<p>Access gives the new team the number 5, so Jo has the TeamID 5.</p>", ["New record: TeamName = Gold Lions, Coach = Ms Reed", "[Open Players]", "New record: PlayerName = Jo, TeamID = 5, ShirtNumber = 2"], plain(teams(TEAMS + [[5, "Gold Lions", "Ms Reed"]]), players(PLAYERS + [[8, "Jo", 5, 2]])))],
    "remember": REM[3]})
C.append({
    "id": "make-a-relationship", "lesson": "make-a-relationship", "title": "Make a relationship",
    "intro": "<p>In the <strong>Relationships window</strong>, you tell Access which two fields belong together. A line then goes from key to key.</p><p>The records in the tables do not change. Access saves the relationship when you click Create.</p>",
    "terms": terms("Relationships window", "Edit Relationships"),
    "steps": ["Close the two tables.", "Choose <strong>Database Tools</strong> &gt; <strong>Relationships</strong>.", "Add both tables.", "Drag the primary key onto the foreign key.", "Check the two fields in the box, and click <strong>Create</strong>."],
    "access": REL, "images": [img("the-relationships-window"), img("drag-one-key-onto-the-other")],
    "example": {"title": "Link the teams and the players", "intro": "<p>Drag <strong>TeamID</strong> from Teams onto <strong>TeamID</strong> in Players, and click <strong>Create</strong>. On a phone, tap one field and then the other.</p>", "base": club(open="Relationships"),
                "explain": ["The box shows TeamID two times: once for each table.", "The type is One-To-Many, because TeamID is the primary key of only one of the two tables.", "To change or delete the relationship, click the button Edit Relationships."]},
    "mistakes": [{"wrong": "Dropping the key on PlayerID", "why": "Then player 1 belongs to team 1, player 2 to team 2, and so on.", "right": "Drop it on the foreign key, TeamID"}, {"wrong": "Trying to make the link while a table is open", "why": "Access cannot change a table that is in use.", "right": "Close both tables first"}],
    "practice": [
        task("Easy", "Make the link", "<p>Link <strong>Teams</strong> to <strong>Players</strong>.</p>", club(open="Relationships"), "<p>Drag TeamID onto TeamID, and click Create.</p>", ["[Link Teams.TeamID to Players.TeamID]"], club(on=False)),
        task("Medium", "The wrong field", "<p>This relationship links TeamID to <strong>ShirtNumber</strong>. Mend it, so that it links <strong>TeamID</strong> to <strong>TeamID</strong>.</p>", club(relations=[["Teams", "TeamID", "Players", "ShirtNumber"]], open="Relationships"), "<p>Click Edit Relationships and choose TeamID in the list for Players. You can also delete the line and make a new one.</p>", ["[Delete the link Teams to Players]", "[Link Teams.TeamID to Players.TeamID]"], club(on=False))],
    "remember": REM[4]})
C.append({
    "id": "referential-integrity", "lesson": "referential-integrity", "title": "Referential integrity",
    "intro": "<p><strong>Referential integrity</strong> is a rule: every foreign key must have a match in the other table. You switch it on with the box <strong>Enforce Referential Integrity</strong>.</p><p>Then Access stops a player for a team that is not there. It also stops you when you delete a team that still has players.</p>",
    "terms": terms("Referential integrity", "Orphan record", "1 and \u221e"),
    "steps": ["Check that every foreign key has a match.", "Open the Relationships window.", "Click the line, and then <strong>Edit Relationships</strong>.", "Tick <strong>Enforce Referential Integrity</strong> and click <strong>OK</strong>.", "Look for 1 and \u221e on the line."],
    "access": RULE, "images": [img("the-signs-on-the-line"), img("what-referential-integrity-stops"), img("an-orphan-record")],
    "example": {"title": "What can you delete?", "intro": "<p>The rule is on. Try to delete the <strong>Red Foxes</strong> in Teams. Then try to delete the <strong>White Bears</strong>.</p>", "base": club(on=True, open="Teams"),
                "explain": ["Access does not delete the Red Foxes, because they still have 3 players.", "It deletes the White Bears, because they have no players.", "Without the rule, the players of the Red Foxes would be orphan records."]},
    "mistakes": [{"wrong": "Adding the player before the team", "why": "The foreign key has no match yet.", "right": "First the team, then its players"}, {"wrong": "Switching the rule on while there are orphan records", "why": "Access says no.", "right": "Mend the wrong numbers first"}],
    "practice": [
        task("Easy", "Switch it on", "<p>The tables are linked, but the rule is off. Switch on <strong>Enforce Referential Integrity</strong>.</p>", club(on=False, open="Relationships"), "<p>Now the line has the marks 1 and \u221e.</p>", ["[Edit the link Teams to Players: Enforce Referential Integrity]"], club(on=True)),
        task("Medium", "A player with no team", "<p>One player has a TeamID that is not in Teams. It is <strong>Emil</strong>, and he plays for the <strong>Blue Owls</strong>. Mend the number. Then switch on <strong>Enforce Referential Integrity</strong>.</p>", club(teams(), players(changed(PLAYERS, 5, 2, 6)), on=False, open="Players"), "<p>Emil had the TeamID 6. The Blue Owls are number 2. After that, Access lets you switch the rule on.</p>", ["Record 5 (Emil): TeamID = 2", "[Open Relationships]", "[Edit the link Teams to Players: Enforce Referential Integrity]"], club(on=True))],
    "remember": REM[5]})
C.append({
    "id": "a-query-on-two-tables", "lesson": "a-query-on-two-tables", "title": "A query on two tables",
    "intro": "<p>A query can take fields from both tables. The <strong>join line</strong> comes from the relationship, and it puts the right records together.</p><p>The result has only records that match. A team with no players is not there.</p>",
    "terms": terms("Join line", "Table row", "Matching records"),
    "steps": ["Choose <strong>Create</strong> &gt; <strong>Query Design</strong> and add both tables.", "Check that there is a line between them.", "Double-click the fields that you need, from both tables.", "Add criteria and a sort order, as in every query.", "Click <strong>Run</strong>, and save the query."],
    "access": QRY, "images": [img("a-query-on-two-tables"), img("only-records-that-match")],
    "example": {"title": "Players with their teams", "intro": "<p>This query shows each player with the name of the team. Click <strong>Run</strong>. Which team is missing?</p>", "base": club(on=True, query=True, queries=[q("Team list", ["TeamName", {"sort": "Ascending"}], ["PlayerName", P], view="design")], open="Team list"),
                "explain": ["There are 7 records, one for each player.", "Red Foxes is there 3 times, because the team has 3 players.", "The White Bears are missing, because they have no players."]},
    "mistakes": [{"wrong": "Two tables with no line between them", "why": "Access puts every team beside every player: 4 \u00d7 7 = 28 records.", "right": "Make a relationship first"}, {"wrong": "Showing the foreign key to people", "why": "Nobody knows what team 2 is.", "right": "Show the name from the other table"}],
    "practice": [
        task("Easy", "Who is your coach?", "<p>Make a query on both tables that shows <strong>PlayerName</strong> and <strong>Coach</strong>. Save it as <strong>Coach list</strong>.</p>", club(on=True, query=True), "<p>PlayerName comes from Players and Coach comes from Teams. The order of the fields does not matter.</p>", ["[Create a query in Design View]", "[Add table Teams]", "[Add table Players]", "[Add field PlayerName]", "[Add field Coach]", "[Save Query1 as Coach list]"], club(on=True, query=True, queries=[q("Coach list", ["PlayerName", P], ["Coach"])])),
        task("Medium", "Only the Red Foxes", "<p>Make a query that shows <strong>PlayerName</strong> and <strong>ShirtNumber</strong>, only for the team <strong>Red Foxes</strong>. Do not show the team. Sort by <strong>ShirtNumber</strong>, Ascending. Save it as <strong>Red Foxes</strong>.</p>", club(on=True, query=True), "<p>The result is Fay 3, Ali 7 and Carl 10. TeamName is in the grid, but it has no tick in Show.</p>",
             ["[Create a query in Design View]", "[Add table Teams]", "[Add table Players]", "[Add field PlayerName]", "[Add field ShirtNumber]", "[Add field TeamName]", "Column ShirtNumber: Sort = Ascending", "Column TeamName: Criteria = Red Foxes, Show = No", "[Save Query1 as Red Foxes]"],
             club(on=True, query=True, queries=[q("Red Foxes", ["PlayerName", P], ["ShirtNumber", {**P, "sort": "Ascending"}], ["TeamName", {"criteria": '"Red Foxes"', "show": False}])]))],
    "remember": REM[6]})

if __name__ == "__main__":
    (PC / "notes-9.json").write_text(json.dumps({
        "title": "Section 9 Notes: Two Tables",
        "summary": "Detailed notes for Access Basic Section 9: repeated data, primary and foreign keys, one to many, relationships, referential integrity and queries on two tables, with diagrams, databases to try and practice tasks.",
        "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wrote notes-9.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
