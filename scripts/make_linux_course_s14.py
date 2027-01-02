"""Linux course, Section 14: Automate, Challenge and Final Project. See linux_course_lib.py."""
from linux_course_lib import *

SUDO = {"sudo": True}
BROKEN = {"sudo": True, "procs": ["thumbnailer"],
          "add": {"/etc/nestcam.conf": {"text": "camera=nest\nport=8080\n", "mode": "640", "owner": "root:root"}},
          "services": {"nestcam": {"st": "failed", "enabled": False, "say": "ERROR: cannot read /etc/nestcam.conf: Permission denied"}}}

# The station tool. The finished text of 14.4; 14.3 builds the first half of it.
TOP = ["#!/bin/bash", "# station.sh: looks after the files of Puffin Point", "set -euo pipefail",
       'STATION="$HOME/station"', 'BACKUPS="$HOME/backups"', 'LOG="$HOME/station.log"', 'mkdir -p "$BACKUPS"', ""]
LOGGER = ['log() { echo "$(date +%F) $1" >> "$LOG"; }', ""]
BACKUP = ["backup() {", "  local file", '  file="$BACKUPS/station-$(date +%F).tar.gz"', '  if tar -czf "$file" -C "$HOME" station &&',
          '    tar -tzf "$file" > /dev/null; then', '    log "Backup made"', '    echo "Saved $file"', "  else", '    log "Backup FAILED"',
          '    echo "The backup is broken" >&2', "    return 1", "  fi", "}", ""]
REPORT = ["report() {", "  {", '    echo "Birds:"', '    cat "$STATION"/sightings/*.csv |', "      awk -F, '$1 != \"date\" {t[$2] += $3}",
          "        END {for (b in t) print t[b], b}' | sort -nr", '    echo "Errors:"', '    cat "$STATION"/logs/*.log | grep -c ERROR || true',
          '  } > "$HOME/report.txt"', '  log "Report made"', "}", ""]
CLEAN = ["clean() {", '  find "$BACKUPS" -name "station-*.tar.gz" \\', "    -mtime +30 -delete", '  log "Old backups removed"', "}", ""]
START = TOP + ["# Write log, backup and report here", "", 'case "${1:-help}" in', "  backup) backup ;;", "  report) report ;;",
               '  help) echo "Use: station.sh backup or report" ;;', "esac"]
PART1 = TOP + LOGGER + BACKUP + REPORT + START[-5:]
FINAL = TOP + LOGGER + BACKUP + REPORT + CLEAN + ['case "${1:-help}" in', "  backup) backup ;;", "  report) report ;;", "  clean) clean ;;",
                                                  '  help) echo "Use: station.sh backup, report or clean" ;;', "  *)",
                                                  '    echo "Unknown word: $1" >&2', "    exit 1", "    ;;", "esac"]
TOOL = {"~/station.sh": {"text": "\n".join(FINAL) + "\n", "mode": "755", "owner": "robin:robin"}}


def edit(file, *run):
    return {"edit": "station.sh", "file": file, "mode": "755", "run": list(run)}


OLD = {"~/backups/station-2027-04-15.tar.gz": {"text": "old\n", "days": 60},
       "~/backups/station-2027-06-10.tar.gz": {"text": "new\n", "days": 4},
       "~/backups/photos-2027-04-15.tar.gz": {"text": "keep\n", "days": 60}}
MORE = {"~/station/sightings/april.csv": "date,bird,count,ranger\n2027-04-02,puffin,100,Mei\n",
        "~/station/logs/thursday.log": "08:00 ERROR Test\n"}


def has(text):
    return {"type": "output_has", "text": text}


def runs(label, fail, command, checks, **more):
    return check("runs", label, fail, command=command, checks=checks, **more)


def there(path):
    return {"type": "exists", "path": path}


L = [
    lesson("do-it-on-time-with-cron", "Do It on Time with cron", "Let the computer run a command for you at the time that you choose.",
        learn("A helper that watches the clock", "<p>Some jobs must happen every day, even when nobody is there. <strong>cron</strong> is a service that starts commands at set times. Your list of jobs is called your <strong>crontab</strong>.</p><!--term--><!--term-->",
              terms=[term("cron", "The service that runs commands at set times."), term("crontab", "Your list of cron jobs, one job on each line.", "crontab -l")],
              after="<p>Each job is one line: five fields for the time, then the command. The computer must be on at that time. cron does not run a missed job later.</p>"),
        learn("The five fields", "<p>The order of the fields never changes. A star <code>*</code> means every value.</p>"
              + table(["Line starts with", "It runs"], ["<code>30 6 * * *</code>", "Every day at 06:30"], ["<code>0 7 * * 1</code>", "Every Monday at 07:00"], ["<code>*/15 * * * *</code>", "Every 15 minutes"], ["<code>0 9 1 * *</code>", "On day 1 of each month at 09:00"]),
              image=pic("cron-five-fields.svg", "The cron line 30 6 * * 1-5 with a name over each field: minute 30, hour 6, day of the month any, month any, weekday 1 to 5. It runs at 06:30 from Monday to Friday."),
              after="<p>For the weekday, 1 is Monday and 0 is Sunday. <code>1-5</code> means Monday to Friday.</p>",
              cheat=cheat(("m h day month weekday command", "The shape of a cron line"), ("*/15", "Every 15th value, such as every 15 minutes"))),
        learn("Read and change your list", "<p><code>crontab -e</code> opens your list in an editor. Type the job, save and leave. <code>crontab -l</code> shows the list.</p>"
              + danger("crontab -r deletes every job", "<code>crontab -r</code> removes <strong>your whole list, without asking</strong>. The letter r sits next to e on the keyboard. Keep a copy first: <code>crontab -l &gt; my-cron.txt</code>. To change jobs, use <code>crontab -e</code>.")
              + other("A real Ubuntu may ask which editor you want the first time. Choose nano. Linux can also plan jobs with <strong>systemd timers</strong>. This course uses cron."),
              cheat=cheat(("crontab -e", "Changes your cron jobs"), ("crontab -l", "Lists your cron jobs"), ("crontab -r", "Deletes ALL your cron jobs without asking"))),
        learn("cron does not see what you see", "<p>A command can work in your terminal and fail in cron. cron starts in your home folder, and its <code>PATH</code> is very short. It has no window, so you do not see the errors.</p>",
              after=bullets("Write <strong>full paths</strong>, such as <code>/home/robin/bin/report.sh</code>.", "Save the output: <code>&gt;&gt; /home/robin/cron.log 2&gt;&amp;1</code> adds the output and the errors to a file.", "In a cron line, the sign <code>%</code> has a special meaning. Put commands such as <code>date +%F</code> in a script, and let cron run the script.")),
        learn("Watch a job run", "<p>On the practice computer you do not have to wait. Press the clock button, and it jumps to the next job.</p>",
              code=["crontab -e", "» */15 * * * * date >> /home/robin/cron.log", "^T", "cat cron.log"],
              after="<p>The file <code>cron.log</code> now holds the date that the job wrote. On a real computer, wait a quarter of an hour and look.</p>"),
        quiz("When does a job with 0 18 * * 5 run?", ["Every Friday at 18:00", "Every day at 05:18", "On day 5 of each month at 18:00", "Every 18 minutes in May"],
             "Minute 0, hour 18, any day of the month, any month, weekday 5, which is Friday.",
             predict=True, code=["crontab -e", "» 0 18 * * 5 date >> /home/robin/cron.log", "^T", "cat cron.log"]),
        quiz("A script works when you run it by hand, but not from cron. What is a likely reason?",
             ["cron has a short PATH and starts in another folder", "cron only runs scripts on Mondays", "cron cannot run any script with a variable in it", "cron needs the terminal window to stay open"],
             "Use full paths, and send the output to a file, so that you can read the error."),
        quiz("You want to add one more job. Which command do you type?", ["crontab -e", "crontab -r", "crontab -l", "cron add"],
             "-e edits the list. -r deletes all of it, and -l only shows it."),
        fill("Complete the line. It runs at 07:30, from Monday to Friday.", ["[[30]] [[7]] * * [[1-5]] /home/robin/bin/report.sh"], ["19", "0-5"],
             "The minute comes first, then the hour. Weekdays 1 to 5 are Monday to Friday."),
        task("Your turn: a daily report", "<p>The script <code>/home/robin/bin/report.sh</code> is ready. Plan it in cron.</p>"
             + steps("Run it <strong>every day at 06:30</strong>.", "Add its output and its errors to <code>/home/robin/cron.log</code>.", "List your jobs."),
             [check("cron", "The job is planned for 06:30 each day, with a log", "Write five time fields, the full path of the script, then >> the full path of the log, then 2>&1.",
                    pattern=r"^30 0?6 \* \* \* /home/robin/bin/report\.sh >> ?/home/robin/cron\.log 2>&1$"),
              check("typed", "Lists the jobs", "Use crontab with the option that lists.", pattern=r"^crontab -l$")],
             ["crontab -e", "» 30 6 * * * /home/robin/bin/report.sh >> /home/robin/cron.log 2>&1", "crontab -l"],
             "Minute 30, hour 6, then three stars. In the editor, save with Ctrl + O and leave with Ctrl + X.",
             cmd={"add": {"/home/robin/bin/report.sh": {"text": "#!/bin/bash\ndate\n", "mode": "755", "owner": "robin:robin"}}}),
        learn("What you know now", "<p>The computer can now work while you sleep. Next comes a test: a server with problems.</p>",
              remember=["A cron line has five times: minute, hour, day, month, weekday. Then the command.", "Use full paths, and save the output with <code>&gt;&gt; file 2&gt;&amp;1</code>.", "<code>crontab -r</code> deletes all jobs. Use <code>-e</code> to change them."]),
    ),
    lesson("advanced-challenge", "Advanced Challenge: Rescue the Server", "Find and repair three faults on your own, with no steps given.",
        learn("A message from the station", "<p>Mei sends you a message: <em>\"Robin, help! The camera page is gone, and the computer is very slow. It must work again, also after a restart.\"</em></p>"
              "<p>This time nobody gives you the commands. You have learned all of them. The camera page is at <code>http://localhost:8080</code>.</p>"),
        learn("How to search for a fault", "<p>Good repair work is calm work. Look first, change later. Write down what you check and what you see. Change <strong>one thing</strong>, then test again.</p>",
              image=pic("rescue-in-order.svg", "Four steps in a loop. 1 Look: which programs and services run. 2 Read: the log says why. 3 Change one thing. 4 Test, and go back to look if it still fails.")),
        quiz("A web page on your server does not open. What do you check first?", ["If its service runs, and what its log says", "If the server has a newer version of Linux", "How to delete and install the service again", "If another computer can be used instead"],
             "The status and the log are quick to read, change nothing and often name the fault."),
        quiz("A log says: cannot read nest.conf: Permission denied. Which repair is best?", ["Give the group of the service the right to read it", "Let everybody read and write it with chmod 777", "Run the camera service as the user root from now on", "Delete the file, so that nothing can be denied"],
             "Give only the right that is missing, to the one who needs it. 777 lets anybody change the file."),
        quiz("Who may read this file?", ["root, and members of the group shadow", "Only the user robin", "Every user of the computer", "Nobody at all"],
             "rw for the owner root, r for the group shadow, nothing for others. Read the group when a service cannot open a file.", predict=True, code=["ls -l /etc/shadow"]),
        quiz("A service runs now. What makes it start again after a restart of the computer?", ["systemctl enable", "systemctl status", "systemctl restart", "journalctl -u"],
             "start and restart act now. enable sets what happens at each start of the computer."),
        fill("Complete the command that shows the last 20 lines of the camera log.", ["journalctl [[-u]] nestcam [[-n]] 20"], ["-f", "-l"],
             "-u picks one service, and -n sets how many lines you see."),
        task("Challenge: rescue the server", "<p>Find and repair all the faults. No steps are given.</p>"
             + bullets("The slow computer is fast again.", "The camera service <code>nestcam</code> runs, and <code>curl</code> shows the page at <code>http://localhost:8080</code>.", "The service starts by itself after a restart.", "Other users must not be able to read or change its settings file.")
             + "<p>The service runs as the user <code>nestcam</code>, in the group <code>nestcam</code>. The password for sudo is not asked here.</p>",
             [check("no_process", "Nothing eats the processor", "One program uses almost all of the processor. Find it in the list of processes and stop it.", name="thumbnailer"),
              check("service", "The camera service runs", "Read the status and the log of nestcam. The log names a file.", name="nestcam", **{"is": "running"}),
              check("service", "It starts after a restart", "Running now is not enough. One systemctl word makes it start at each start.", name="nestcam", enabled=True),
              check("mode", "Others have no rights on the settings file", "Do not open the file to everybody. Only the group of the service needs to read it.", path="/etc/nestcam.conf", lacks="o+rw", given=True),
              check("typed", "Tests the camera page", "Use curl with the address http://localhost:8080 after your repair.", pattern=r"^curl( -\S+)* (http://)?(localhost|127\.0\.0\.1|puffin):8080/?$")],
             ["ps aux", "pkill thumbnailer", "systemctl status nestcam", "journalctl -u nestcam -n 5", "ls -l /etc/nestcam.conf", "sudo chgrp nestcam /etc/nestcam.conf",
              "sudo chmod 640 /etc/nestcam.conf", "sudo systemctl restart nestcam", "sudo systemctl enable nestcam", "curl -I http://localhost:8080"],
             "Check the processes first, then the status and log of nestcam. Then look at the owner and group of the file in the log.", cmd=BROKEN, project=True, error_ok=True),
        learn("What you know now", "<p>You repaired a server as an administrator does. Next you will build your own tool for the station.</p>",
              remember=["Look and read the log before you change anything.", "Give only the right that is missing, never <code>777</code>.", "<code>enable</code> makes a service start after a restart."]),
    ),
    lesson("final-project-part-1", "Final Project, Part 1: Backup and Report", "Plan a tool for the station, then build and test its first two parts.",
        learn("Plan before you type", "<p>Your last project is <code>station.sh</code>, a tool that looks after the station. You type a word after its name, and it does that job.</p>",
              image=pic("station-tool-plan.svg", "The script station.sh with four words: backup packs the station folder, report counts birds and errors, clean removes old backups, and help shows the words."),
              after="<p>Do not write it all at once. Build one part, test it, then go on. This lesson builds <code>backup</code> and <code>report</code>.</p>"),
        quiz("You start a script with four jobs. What do you do first?", ["Write one job and test it", "Write all four, then test once", "Plan its time in cron first", "Delete the old backups"],
             "With one new part, you know where to look when something fails."),
        learn("The top of the tool", "<p>Variables hold the folders, so each path is written only once. The function <code>log</code> adds the date and a message to a log file.</p>"
              + script(*TOP[:7], "", LOGGER[0])
              + "<p><code>$1</code> inside a function is the word that you give to the function, such as <code>log \"Backup made\"</code>.</p>"),
        learn("Pack and check", "<p>The option <code>-C \"$HOME\"</code> tells <code>tar</code> to go to that folder first. Then the archive holds <code>station/</code> and not the whole path. A backup is only good if you can read it, so <code>tar -tzf</code> lists it as a test.</p>"
              + script(*BACKUP[:-1]),
              after="<p>The <code>&amp;&amp;</code> after <code>if</code> is important: the second <code>tar</code> runs only if the first one worked, and <code>if</code> is true only when both worked. If packing or reading fails, the script goes to <code>else</code> and writes Backup FAILED in the log. A line that ends with <code>&amp;&amp;</code> goes on in the next line.</p><p>The list goes to <code>/dev/null</code>, because you only need to know if it worked.</p>", cheat=cheat(("tar -C folder", "Goes to the folder before it packs or unpacks"))),
        quiz("How can a script test that a new backup can be read?", ["List it with tar -tzf and check that it worked", "Look if the file name holds today's date", "Delete the folder and see what comes back", "Make a second backup with the same name"],
             "tar -tzf reads the whole archive. If it is broken, the command fails."),
        learn("One report from many commands", "<p>Braces <code>{ }</code> group commands. One <code>&gt;</code> after the closing brace sends the output of <strong>all</strong> of them to one file.</p>",
              code=["{ echo \"Birds:\"; wc -l station/sightings/*.csv; } > list.txt", "cat list.txt"],
              after="<p>On one line, put a space after <code>{</code> and a <code>;</code> before <code>}</code>.</p>", cheat=cheat(("{ a; b; } > file", "Sends the output of several commands to one file"))),
        learn("The report", "<p>In <code>awk</code>, the condition <code>$1 != \"date\"</code> skips the heading lines: <code>!=</code> means \"is not\", so only lines that do not have date in column 1 are used. <code>awk</code> then adds up the third column for each bird, and <code>sort -nr</code> puts the biggest number first.</p>"
              + script(*REPORT[:-1])
              + "<p><code>grep -c</code> counts lines. When it counts 0, its exit status is 1, which means failed. <code>|| true</code> stops <code>set -e</code> from ending the script then.</p>"),
        quiz("This runs in station. What does it show?", ["4", "0", "ERROR", "12"],
             "cat joins the three logs, and grep -c counts the lines with ERROR.", predict=True, code=["cat logs/*.log | grep -c ERROR"], cmd={"start": "~/station"}),
        fill("Complete the lines of the backup.", ["[[local]] file", "file=\"$BACKUPS/station-[[$(date +%F)]].tar.gz\"", "if tar -czf \"$file\" -C \"$HOME\" station &&", "  tar [[-tzf]] \"$file\" > /dev/null; then"], ["-xzf", "$date"],
             "local keeps the variable inside the function. $(date +%F) writes today's date, and -tzf lists the archive."),
        task("Build it: log, backup and report", "<p>The file <code>station.sh</code> has its top part and its <code>case</code> already. Write three functions at the comment line, then run the tool.</p>"
             + steps("<code>log</code> adds the date and <code>$1</code> to <code>\"$LOG\"</code>.", "<code>backup</code> packs <code>station</code> into <code>\"$BACKUPS\"</code> as <code>station-</code>, today's date, <code>.tar.gz</code>. It checks the archive, logs <strong>Backup made</strong> and shows <strong>Saved</strong> and the file.",
                     "<code>report</code> writes the bird totals and the number of ERROR lines to <code>$HOME/report.txt</code>, and logs <strong>Report made</strong>."),
             [check("code_has", "Has the function log", "Start the function with log() {", pattern=r"^\s*(function )?log ?(\(\))? ?\{"),
              runs("backup makes a checked archive and logs it", "Use tar -czf with the date in the name, and -C \"$HOME\" station. Show Saved, and log Backup made.", "./station.sh backup",
                   [{"type": "archive_has", "path": "backups/station-2027-06-14.tar.gz", "text": ["march.csv", "monday.log"]}, has("Saved"), {"type": "file_has", "path": "station.log", "text": "Backup made"}]),
              runs("report writes the totals", "Write Birds: and the totals, then Errors: and the count, to $HOME/report.txt", "./station.sh report",
                   [{"type": "file_has", "path": "report.txt", "text": ["93 puffin", "80 gull", "33 tern", "8 seal", "4"]}, {"type": "file_has", "path": "station.log", "text": "Report made"}]),
              runs("report counts new files too", "Do not type the numbers yourself. Read all csv and log files each time.", "./station.sh report",
                   [{"type": "file_has", "path": "report.txt", "text": ["193 puffin", "5"]}], add=MORE)],
             PART1, "Copy the shapes from the lesson. Each function has name() {, its commands, and a closing brace on its own line.",
             cmd=edit(START, "./station.sh backup", "./station.sh report"), project=True),
        learn("What you know now", "<p>Your tool packs and reports. Keep it: in part 2 it learns to tidy up and to run by itself.</p>",
              remember=["Build one part, test it, then go on.", "Test a backup by listing it with <code>tar -tzf</code>.", "<code>{ } > file</code> collects the output of several commands."]),
    ),
    lesson("final-project-part-2", "Final Project, Part 2: Clean, Check and Schedule", "Delete old backups safely, handle wrong words, and put your tool on a timetable.",
        learn("Which files may go?", "<p>Backups pile up. <code>clean</code> removes only files that pass <strong>both</strong> tests: the name starts with <code>station-</code>, and the file changed more than 30 days ago. <code>find</code> counts whole days, so a file goes when it is at least 31 days old.</p>"
              + script(*CLEAN[:-1])
              + "<p>A <code>\\</code> at the very end of a line means that the command goes on in the next line.</p>",
              image=pic("old-backups.svg", "Three files in the folder backups. station- from 60 days ago is deleted. station- from 4 days ago is kept because it is new. photos- from 60 days ago is kept because of its name.")),
        learn("Look before you delete", "<p>First make a test file that looks old: <code>touch -d \"40 days ago\"</code> gives a file that date. Then run <code>find</code> <strong>without</strong> <code>-delete</code>. It shows what would go.</p>"
              + danger("-delete removes files for good", "<code>find ... -delete</code> does not ask, and there is no bin. <strong>Deleted backups cannot come back.</strong> Run the line without <code>-delete</code> first, read the list, and test on copies. Put <code>-delete</code> at the <strong>end</strong>. At the front, <code>find</code> deletes everything in the folder, whatever its name or age, and the folder too."),
              code=["mkdir -p backups", "touch -d \"40 days ago\" backups/station-test.tar.gz", "find backups -name \"station-*.tar.gz\" -mtime +30"],
              cheat=cheat(("touch -d \"40 days ago\" file", "Gives a file an older date, for a test"), ("find ... -mtime +30", "Finds files changed more than 30 days ago"))),
        quiz("Why does clean use -name \"station-*.tar.gz\"?", ["So that it can only delete its own backups", "So that find works faster on large drives", "So that the newest backup is packed again", "So that the files get today's date"],
             "Other files may be in the folder. A narrow pattern protects them."),
        quiz("A file changed 4 days ago. Will find with -mtime +30 show it?", ["No, it is not old enough", "Yes, every file is shown", "Yes, 4 is less than 30", "Only with sudo"],
             "+30 means more than 30 days ago.", predict=True, code=["touch -d \"4 days ago\" new.txt", "find . -name \"new.txt\" -mtime +30"]),
        learn("Say when something is wrong", "<p>In a <code>case</code>, the last branch <code>*)</code> catches every other word. It shows a message on the error output and ends with <code>exit 1</code>.</p>"
              + script("case \"${1:-help}\" in", "  clean) clean ;;", "  *)", "    echo \"Unknown word: $1\" >&2", "    exit 1", "    ;;", "esac")
              + "<p>cron and other scripts read that number. 0 means that the job worked.</p>"),
        quiz("Why does the tool end with exit 1 after a wrong word?", ["So that other programs can see that it failed", "So that the terminal window closes at once", "So that the script runs one more time", "So that all backups are removed"],
             "The exit status is the answer to: did it work?"),
        fill("Complete the lines of the tool.", ["find \"$BACKUPS\" -name \"[[station-*.tar.gz]]\" -mtime [[+30]] -delete", "echo \"Unknown word: $1\" >&2", "[[exit]] 1"], ["*", "-30", "return0"],
             "The name pattern and +30 choose the old backups. exit 1 tells others that the script failed."),
        task("Build it: clean, help and wrong words", "<p>Finish <code>station.sh</code>.</p>"
             + steps("Add the function <code>clean</code>. It deletes backups named <code>station-*.tar.gz</code> in <code>\"$BACKUPS\"</code> that are older than 30 days, and logs <strong>Old backups removed</strong>.", "Add <code>clean</code> to the <code>case</code>.",
                     "Let <code>help</code> show <strong>Use: station.sh backup, report or clean</strong>.", "For any other word, show <strong>Unknown word:</strong> and the word, and exit with 1."),
             [runs("clean removes old station backups only", "Use find with -name \"station-*.tar.gz\", -mtime +30 and -delete, and log the job.", "./station.sh clean",
                   [{"type": "gone", "path": "backups/station-2027-04-15.tar.gz"}, there("backups/station-2027-06-10.tar.gz"), there("backups/photos-2027-04-15.tar.gz"), {"type": "file_has", "path": "station.log", "text": "Old backups removed"}], add=OLD),
              runs("help names all three jobs", "Change the help line to name backup, report and clean.", "./station.sh help", [has("backup, report or clean")]),
              runs("A wrong word gives a message and status 1", "Add a *) branch that shows Unknown word: $1 and then uses exit 1.", "./station.sh oops", [has("Unknown word: oops"), {"type": "exit", "is": 1}])],
             FINAL, "clean is a function with two lines inside. In the case, *) comes last.", cmd=edit(PART1, "./station.sh backup", "./station.sh clean", "./station.sh oops"), project=True, error_ok=True),
        task("Put it on the timetable", "<p>Your finished tool is <code>/home/robin/station.sh</code>. Plan two jobs in cron.</p>"
             + steps("A <strong>backup</strong> every night at 02:00.", "A <strong>report</strong> every Monday at 07:00.", "Add the output and errors of both to <code>/home/robin/cron.log</code>.", "List your jobs."),
             [check("cron", "Backup every night at 02:00", "Minute 0, hour 2, three stars, the full path of the tool, then backup and the log.", pattern=r"^0 0?2 \* \* \* /home/robin/station\.sh backup >> ?/home/robin/cron\.log 2>&1$"),
              check("cron", "Report every Monday at 07:00", "Minute 0, hour 7, and 1 in the weekday field. Then the full path, report and the log.", pattern=r"^0 0?7 \* \* (1|[Mm]on) /home/robin/station\.sh report >> ?/home/robin/cron\.log 2>&1$"),
              check("typed", "Lists the jobs", "Use crontab -l", pattern=r"^crontab -l$")],
             ["crontab -e", "» 0 2 * * * /home/robin/station.sh backup >> /home/robin/cron.log 2>&1", "» 0 7 * * 1 /home/robin/station.sh report >> /home/robin/cron.log 2>&1", "crontab -l"],
             "Each job is one line in the same editor. The weekday field is the fifth one.", cmd={"add": TOOL}),
        learn("What you know now", "<p>You built a real tool. It saves, reports and tidies, and cron runs the backup and the report by itself. Run <code>clean</code> by hand, after you have looked at the list. One lesson is left.</p>",
              remember=["Run <code>find</code> without <code>-delete</code> first.", "Catch wrong words with <code>*)</code> and end with <code>exit 1</code>.", "In cron, use the full path of your script."]),
    ),
    lesson("final-quiz-and-certificate", "Final Quiz and Certificate", "Show what you know from all 14 sections, run your tool and get your certificate.",
        learn("Look how far you came", "<p>You started with <code>echo</code>. Now you can do all this:</p>"
              + table(["Level", "You can"], ["Basic", "Move around, and make, copy, move and delete files and folders"], ["Intermediate", "Search, join commands with pipes, set permissions and make archives"],
                      ["Advanced", "Watch programs and services, install software, use networks, write scripts and plan jobs"])
              + "<p>Twelve questions, some blanks and one last run are waiting.</p>"),
        quiz("Which command shows the folder that you are in?", ["pwd", "ls", "cd", "whoami"], "pwd means print working directory."),
        quiz("You want to see hidden files too. Which command do you use?", ["ls -a", "ls -l", "ls -h", "ls -r"], "-a means all, with the names that start with a dot."),
        quiz("What does the sign | do?", ["Sends the output of one command into the next", "Saves the output of a command in a file", "Runs the next command only after an error", "Runs the second command before the first one starts"],
             "This is a pipe. The second command reads what the first one writes."),
        quiz("A file has the permissions rw-r-----. Who may change it?", ["Only the owner", "The owner and the group", "Every user", "Nobody"], "Only the first three letters have w, and they are for the owner."),
        quiz("Which command stops a program that has the PID 2731?", ["kill 2731", "stop 2731", "rm 2731", "ps 2731"], "kill sends a signal to the process with that number."),
        quiz("Which command installs the program tree?", ["sudo apt install tree", "sudo apt update tree", "apt search tree", "sudo install apt tree"], "install adds the program. update only refreshes the list of what you can get."),
        quiz("What does ssh do?", ["Lets you work on another computer over the network", "Packs many files into one smaller file for sending", "Shows which programs use the most memory", "Runs a script at a set time each day"],
             "ssh opens a shell on another computer, and the connection is secret."),
        quiz("A command ends with the exit status 2. What does that tell you?", ["Something went wrong", "It worked twice", "It took two seconds", "Two files changed"], "Only 0 means success."),
        quiz("Where do you put an alias that you want in every new terminal?", ["In ~/.bashrc", "In the crontab", "In /etc/hostname", "In the history"], "Bash runs ~/.bashrc when a new terminal opens."),
        quiz("What is the safest thing to do before rm -r old?", ["Look inside old with ls and check the path", "Add -f, so that no questions come up", "Use sudo, so that nothing is refused", "Run it twice to be sure that it worked"],
             "rm -r removes the folder and all inside, with no bin to get it back."),
        quiz("report.txt holds last week's numbers. What does date > report.txt do to them?", ["It replaces them, and they are lost", "It adds the date below them", "It asks before it changes them", "It makes a copy of them first"],
             "One > empties the file first. Use >> to add to the end."),
        quiz("A web page tells you to paste: curl some-address | sudo bash. What do you do?", ["Do not run it before you have read the script", "Run it, because sudo keeps the computer safe", "Run it without sudo first, and then with sudo", "Run it if the page looks like a good one"],
             "That line runs a stranger's script as the administrator. Download it and read it first, and only use sources that you trust."),
        fill("Complete the commands: count how often each word comes third in the error lines, and allow a script to run.", ["grep ERROR monday.log | cut -d' ' -f3 | [[sort]] | uniq -c", "chmod [[u+x]] station.sh"], ["cat", "u+r"],
             "uniq counts lines that stand together, so sort comes first. u+x lets the owner run the file."),
        fill("Complete the commands: pack a folder, and find a process.", ["tar [[-czf]] logs.tar.gz logs", "ps aux | [[grep]] nestcam"], ["-xzf", "find"],
             "-czf creates a packed archive. grep keeps the lines that hold the word."),
        task("Last run: your tool on a fresh computer", "<p>This is a new practice computer. Your finished <code>station.sh</code> is in your home folder.</p>"
             + steps("Make a backup with the tool.", "Make a report with the tool.", "Read <code>report.txt</code>."),
             [check("exists", "The backup is made", "Run the tool with the word backup.", path="~/backups/station-2027-06-14.tar.gz"),
              check("file_has", "The report is written", "Run the tool with the word report.", path="~/report.txt", text=["Birds:", "Errors:"]),
              check("output_has", "Shows the report", "Show the file report.txt in the window.", text=["Birds:", "puffin", "Errors:"])],
             ["./station.sh backup", "./station.sh report", "cat report.txt"], "Start the tool with ./ and write one word after it.", cmd={"add": TOOL}, project=True),
        learn("Congratulations, Robin!", "<p>You finished all 14 sections. Puffin Point has a tidy computer and a tool of its own, because of you. <strong>Your certificate is on this page.</strong> Type your name and print it.</p>"
              "<p><strong>Where next?</strong> Learn Python with the Python course on this site, learn <strong>Git</strong> to keep every version of your scripts, or set up a small server of your own.</p>"
              "<p><strong>Your safety checklist:</strong></p>"
              + bullets("Read a command before you run it, and never paste one that you do not understand.", "Look before you delete, and keep a backup that you have tested.",
                        "Use <code>sudo</code> only when you know why.", "Only work on computers that are yours, or when the owner says yes."),
              remember=["Build and test in small parts.", "Read errors and logs before you change anything.", "When you are not sure, look it up with <code>man</code> or <code>--help</code>."]),
        certificate=True, certificate_text="and built a station manager in Bash on Linux.",
        certificate_note="This is a certificate of Compute Lounge. It is not an exam certificate, and it is not from Ubuntu."),
]
if __name__ == "__main__":
    write(14, L)
