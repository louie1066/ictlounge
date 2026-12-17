
/*
 * This file is the game engine. It is a JavaScript port of the Open Adventure C source
 * (main.c, misc.c, actions.c, init.c, score.c and saveresume.c), keeping the same structure,
 * function names and comments where it can. The changes are the ones a web page needs:
 *   - the game does not own the screen: text goes out through io.print() and lines come in
 *     through io.readline(), which returns a promise;
 *   - exit() becomes a GameEnd exception;
 *   - save and resume use the browser's storage instead of a file;
 *   - the C macros TOTING, AT, HERE and so on are lower-case functions, because HERE, FOREST
 *     and INSIDE are also the names of motions.
 *
 * Original program: Adventure (rev 2: 20 treasures)
 *  History: Original idea & 5-treasure version (adventures) by Willie Crowther
 *           15-treasure version (adventure) by Don Woods, April-June 1977
 *           20-treasure version (rev 2) by Don Woods, August 1978
 *           Errata fixed: 78/12/25
 *           Revived 2017 as Open Adventure.
 */

const VERSION = "1.7";

/* LCG PRNG parameters tested against Knuth vol. 2. by the original authors */
const LCG_A = 1093;
const LCG_C = 221587;
const LCG_M = 1048576;

const TOKLEN = 5;           // number of significant characters in a token
const NDWARVES = 6;         // number of dwarves
const PIRATE = NDWARVES;    // must be NDWARVES-1 when zero-origin
const DALTLC = LOC_NUGGET;  // alternate dwarf location
const INVLIMIT = 7;         // inventory limit (number of objects)
const INTRANSITIVE = -1;    // illegal object number
const GAMELIMIT = 330;      // base limit of turns
const NOVICELIMIT = 1000;   // limit of turns for novice
const WARNTIME = 30;        // late game starts at game.limit-this
const FLASHTIME = 50;       // turns from first warning till blinding flash
const PANICTIME = 15;       // time left after closing
const BATTERYLIFE = 2500;   // turn limit increment from batteries
const WORD_NOT_FOUND = -1;  // "Word not found" flag value for the vocab lookups
const WORD_EMPTY = 0;       // "Word empty" flag value for the vocab lookups
const CARRIED = -1;         // Player is toting it

/* Special object-state values - integers > 0 are object-specific */
const STATE_NOTFOUND = -1;  // 'Not found" state of treasures
const STATE_FOUND = 0;      // After discovered, before messed with
const STATE_IN_CAVITY = 1;  // State value common to all gemstones

/* Special fixed object-state values - integers > 0 are location */
const IS_FIXED = -1;
const IS_FREE = 0;

/* enum speaktype */
const touch = 0, look = 1, hear = 2, study = 3, change = 4;
/* enum termination */
const endgame = 0, quitgame = 1, scoregame = 2;
/* enum speechpart */
const unknown = 0, intransitive = 1, transitive = 2;
/* word_type_t */
const NO_WORD_TYPE = 0, MOTION = 1, OBJECT = 2, ACTION = 3, NUMERIC = 4;
/* score_t */
const none = 0, splatter = 1, defeat = 2, victory = 3;
/* Phase codes for action returns. The values don't matter, but perturb their order at your peril. */
const GO_TERMINATE = 0, GO_MOVE = 1, GO_TOP = 2, GO_CLEAROBJ = 3, GO_CHECKHINT = 4, GO_WORD2 = 5, GO_UNKNOWN = 6, GO_DWARFWAKE = 7;
/* command_state_t */
const CMD_EMPTY = 0, CMD_RAW = 1, CMD_TOKENIZED = 2, CMD_GIVEN = 3, CMD_PREPROCESSED = 4, CMD_PROCESSING = 5, CMD_EXECUTED = 6;
/* condtype and desttype names used by the travel table */
const cond_goto = "cond_goto", cond_pct = "cond_pct", cond_carry = "cond_carry", cond_with = "cond_with", cond_not = "cond_not";
const dest_goto = "dest_goto", dest_special = "dest_special", dest_speak = "dest_speak";
const cond_order = {cond_goto: 0, cond_pct: 1, cond_carry: 2, cond_with: 3, cond_not: 4};

/* Thrown when the game is over (the C program called exit()). */
class GameEnd extends Error {
    constructor(reason) {
        super("game over");
        this.reason = reason;
    }
}

/* Map a state property value to a negative range, where the object cannot be picked up but the
 * value can be recovered later.  Avoid colliding with -1, which has its own meaning. */
function stashed(prop) {
    return -1 - prop;
}

/* Everything that belongs to one game lives inside this function, so a page can start any number of games. */
function createGame(io, opts) {
    opts = opts || {};
    const conditions = conditions_init.slice();
    const settings = {oldstyle: false, prompt: true};
    let game = newGameState();

    function newGameState() {
        const zeros = n => new Array(n).fill(0);
        return {
            lcg_x: 0,
            abbnum: 5,             // How often to print long descriptions
            bonus: none,           // What kind of finishing bonus we are getting
            chloc: LOC_DEADEND12,  // pirate chest location
            chloc2: LOC_DEADEND13, // pirate chest alternate location
            clock1: WARNTIME,      // # turns from finding last treasure to close
            clock2: FLASHTIME,     // # turns from warning till blinding flash
            clshnt: false,         // has player read the clue in the endgame?
            closed: false,         // whether we're all the way closed
            closng: false,         // whether it's closing time yet
            lmwarn: false,         // has player been warned about lamp going dim?
            novice: false,         // asked for instructions at start-up?
            panic: false,          // has player found out he's trapped?
            wzdark: false,         // whether the loc he's leaving was dark
            blooded: false,        // has player drunk of dragon's blood?
            conds: 0,              // min value for cond[loc] if loc has any hints
            detail: 0,             // level of detail in descriptions
            /* dflag controls the level of activation of dwarves:
             *  0   No dwarf stuff yet (wait until reaches Hall Of Mists)
             *  1   Reached Hall Of Mists, but hasn't met first dwarf
             *  2   Met first dwarf, others start moving, no knives thrown yet
             *  3   A knife has been thrown (first set always misses)
             *  3+  Dwarves are mad (increases their accuracy) */
            dflag: 0,
            dkill: 0,              // dwarves killed
            dtotal: 0,             // total dwarves (including pirate) in loc
            foobar: WORD_EMPTY,    // progress in saying "FEE FIE FOE FOO".
            holdng: 0,             // number of objects being carried
            igo: 0,                // # uses of "go" instead of a direction
            iwest: 0,              // # times he's said "west" instead of "w"
            knfloc: 0,             // knife location; 0 if none, -1 after caveat
            limit: GAMELIMIT,      // lifetime of lamp
            loc: LOC_START,        // where player is now
            newloc: LOC_START,     // where player is going
            numdie: 0,             // number of times killed so far
            oldloc: 0,             // where player was
            oldlc2: 0,             // where player was two moves ago
            oldobj: 0,             // last object player handled
            saved: 0,              // point penalty for saves
            tally: 0,              // count of treasures gained
            thresh: 0,             // current threshold for endgame scoring tier
            trndex: 0,             // not used
            trnluz: 0,             // # points lost so far due to turns used
            turns: 0,              // counts commands given (ignores yes/no)
            zzword: "",            // randomly generated magic word from bird
            abbrev: zeros(NLOCATIONS + 1),   // has location been seen?
            atloc: zeros(NLOCATIONS + 1),    // head of object linked list per location
            dseen: zeros(NDWARVES + 1),      // true if dwarf has seen him
            dloc: [0, LOC_KINGHALL, LOC_WESTBANK, LOC_Y2, LOC_ALIKE3, LOC_COMPLEX, LOC_DEADEND12], // location of dwarves, initially hard-wired in
            odloc: zeros(NDWARVES + 1),      // prior loc of each dwarf, initially garbage
            fixed: zeros(NOBJECTS + 1),      // fixed location of object (if not IS_FREE)
            link: zeros(NOBJECTS * 2 + 1),   // object-list links
            place: zeros(NOBJECTS + 1),      // location of object
            hinted: zeros(NHINTS),           // hinted[i] = true iff hint i has been used.
            hintlc: zeros(NHINTS),           // hintlc[i] = how long at LOC with cond bit i
            prop: zeros(NOBJECTS + 1),       // object state array
        };
    }

    /*
     *  DESTROY(N)  = Get rid of an item by putting it in LOC_NOWHERE
     *  MOD(N,M)    = Arithmetic modulus
     *  TOTING(OBJ) = true if the OBJ is being carried
     *  AT(OBJ)     = true if on either side of two-placed object
     *  HERE(OBJ)   = true if the OBJ is at "LOC" (or is being carried)
     *  CNDBIT(L,N) = true if COND(L) has bit n set (bit 0 is units bit)
     *  LIQUID()    = object number of liquid in bottle
     *  LIQLOC(LOC) = object number of liquid (if any) at LOC
     *  FORCED(LOC) = true if LOC moves without asking for input (COND=2)
     *  DARK(LOC)   = true if location "LOC" is dark
     *  PCT(N)      = true N% of the time (N integer from 0 to 100)
     *  GSTONE(OBJ) = true if OBJ is a gemstone
     *  FOREST(LOC) = true if LOC is part of the forest
     *  OUTSID(LOC) = true if location not in the cave
     *  INSIDE(LOC) = true if location is in the cave or the building at the beginning of the game
     *  INDEEP(LOC) = true if location is in the Hall of Mists or deeper
     *  BUG(X)      = report bug and exit
     */
    function destroy(n) { move(n, LOC_NOWHERE); }
    function mod(n, m) { return n % m; }
    function toting(obj) { return game.place[obj] == CARRIED; }
    function at(obj) { return game.place[obj] == game.loc || game.fixed[obj] == game.loc; }
    function here(obj) { return at(obj) || toting(obj); }
    function cndbit(l, n) { return tstbit(conditions[l], n); }
    function liquid() { return game.prop[BOTTLE] == WATER_BOTTLE ? WATER : game.prop[BOTTLE] == OIL_BOTTLE ? OIL : NO_OBJECT; }
    function liqloc(loc) { return cndbit(loc, COND_FLUID) ? (cndbit(loc, COND_OILY) ? OIL : WATER) : NO_OBJECT; }
    function forced(loc) { return cndbit(loc, COND_FORCED); }
    function dark(dummy) { return !cndbit(game.loc, COND_LIT) && (game.prop[LAMP] == LAMP_DARK || !here(LAMP)); }
    function pct(n) { return randrange(100) < n; }
    function gstone(obj) { return obj == EMERALD || obj == RUBY || obj == AMBER || obj == SAPPH; }
    function forest(loc) { return cndbit(loc, COND_FOREST); }
    function outsid(loc) { return cndbit(loc, COND_ABOVE) || forest(loc); }
    function inside(loc) { return !outsid(loc) || loc == LOC_BUILDING; }
    function indeep(loc) { return loc >= LOC_MISTHALL && !outsid(loc); }
    function bug(x) { throw new Error("Fatal error in the game: " + x); }
    function T_TERMINATE(entry) { return entry.motion == 1; }
    function strtol(text) { return parseInt(text, 10) | 0; }

    /*  I/O routines (speak, pspeak, rspeak, sspeak, get_input, yes) */

    function print(text) {
        io.print(text);
    }

    function vspeak(msg, blank, args) {
        // Do nothing if we got a null pointer or an empty string.
        if (msg === null || msg === undefined || msg.length === 0)
            return;
        if (blank)
            print("\n");
        let rendered = "";
        let pluralize = false;
        let argn = 0;
        // Handle format specifiers (including the custom %S).
        for (let i = 0; i < msg.length; i++) {
            if (msg[i] != '%') {
                /* Ugh.  Least obtrusive way to deal with artifacts "on the floor"
                 * being dropped outside of both cave and building. */
                const next = msg[i + 5];
                if (msg.startsWith("floor", i) && (next === undefined || next == ' ' || next == '.') && !inside(game.loc)) {
                    rendered += "ground";
                    i += 4;
                } else {
                    rendered += msg[i];
                }
            } else {
                i++;
                if (msg[i] == 'd') {
                    const arg = args[argn++];
                    rendered += String(arg | 0);
                    pluralize = (arg != 1);
                }
                if (msg[i] == 's') {
                    rendered += String(args[argn++]);
                }
                if (msg[i] == 'S') {
                    if (pluralize)
                        rendered += 's';
                }
                if (msg[i] == 'V') {
                    rendered += VERSION;
                }
            }
        }
        print(rendered + "\n");
    }

    function speak(msg, ...args) {
        vspeak(msg, true, args);
    }

    function sspeak(msg, ...args) {
        // Like printf: a blank line, the message, then a newline.
        print("\n");
        let argn = 0;
        print(arbitrary_messages[msg].replace(/%([sd])/g, (m, kind) => String(args[argn++])) + "\n");
    }

    function pspeak(msg, mode, blank, skip, ...args) {
        /* Find the skip+1st message from msg and print it.  Modes are:
         * touch = for inventory, what you can touch
         * look = the full description for the state the object is in
         * hear = the sound for the state the object is in
         * study = text on the object. */
        switch (mode) {
        case touch:
            vspeak(objects[msg].inventory, blank, args);
            break;
        case look:
            vspeak(objects[msg].descriptions[skip], blank, args);
            break;
        case hear:
            vspeak(objects[msg].sounds[skip], blank, args);
            break;
        case study:
            vspeak(objects[msg].texts[skip], blank, args);
            break;
        case change:
            vspeak(objects[msg].changes[skip], blank, args);
            break;
        }
    }

    function rspeak(i, ...args) {
        /* Print the i-th "random" message (section 6 of database). */
        vspeak(arbitrary_messages[i], true, args);
    }

    function word_count(str) {
        const words = str.split(/[ \t]+/).filter(w => w.length > 0);
        return words.length;
    }

    async function get_input() {
        // Print a blank line, wait for a line, and echo it so the transcript reads like the terminal version.
        print("\n");
        let input;
        for (;;) {
            input = await io.readline();
            if (input === null || input === undefined)  // Got EOF; return with it.
                return null;
            if (input[0] == '#')  // Ignore comments.
                continue;
            break;
        }
        input = input.replace(/\n.*$/s, "");
        print((settings.prompt ? "> " : "") + input + "\n");
        return input;
    }

    function yes_answer(reply) {
        // Returns true for yes, false for no and undefined for anything else, using the first word only.
        const firstword = (reply.trim().split(/\s+/)[0] || "").toLowerCase();
        if (firstword.startsWith("yes") || firstword.startsWith("y"))
            return true;
        if (firstword.startsWith("no") || firstword.startsWith("n"))
            return false;
        return undefined;
    }

    async function silent_yes() {
        for (;;) {
            const reply = await get_input();
            if (reply === null)
                throw new GameEnd("eof");
            if (reply.length == 0) {
                rspeak(PLEASE_ANSWER);
                continue;
            }
            const answer = yes_answer(reply);
            if (answer !== undefined)
                return answer;
            rspeak(PLEASE_ANSWER);
        }
    }

    async function yes(question, yes_response, no_response) {
        /*  Print message X, wait for yes/no answer.  If yes, print Y and return true;
         *  if no, print Z and return false. */
        for (;;) {
            speak(question);
            const reply = await get_input();
            if (reply === null)
                throw new GameEnd("eof");
            if (reply.length == 0) {
                rspeak(PLEASE_ANSWER);
                continue;
            }
            const answer = yes_answer(reply);
            if (answer === true) {
                speak(yes_response);
                return true;
            } else if (answer === false) {
                speak(no_response);
                return false;
            }
            rspeak(PLEASE_ANSWER);
        }
    }

    /*  Data structure routines */

    function same_word(word, candidate) {
        // strncasecmp(word, candidate, TOKLEN) == 0: only the first five letters count.
        return word.substring(0, TOKLEN).toLowerCase() == candidate.substring(0, TOKLEN).toLowerCase();
    }

    function get_motion_vocab_id(word) {
        // Return the first motion number that has 'word' as one of its words.
        for (let i = 0; i < NMOTIONS; ++i)
            for (const w of motions[i].words)
                if (same_word(word, w))
                    return i;
        return WORD_NOT_FOUND;
    }

    function get_object_vocab_id(word) {
        // Return the first object number that has 'word' as one of its words.
        for (let i = 0; i < NOBJECTS + 1; ++i)
            for (const w of objects[i].words)
                if (same_word(word, w))
                    return i;
        return WORD_NOT_FOUND;
    }

    function get_action_vocab_id(word) {
        // Return the first action number that has 'word' as one of its words.
        for (let i = 0; i < NACTIONS; ++i)
            for (const w of actions[i].words)
                if (same_word(word, w))
                    return i;
        return WORD_NOT_FOUND;
    }

    function is_valid_int(str) {
        return /^-?[0-9]+$/.test(str);
    }

    function get_vocab_metadata(word) {
        /* Check for an empty string */
        if (word === "")
            return {id: WORD_EMPTY, type: NO_WORD_TYPE};
        let ref_num = get_motion_vocab_id(word);
        if (ref_num != WORD_NOT_FOUND)
            return {id: ref_num, type: MOTION};
        ref_num = get_object_vocab_id(word);
        if (ref_num != WORD_NOT_FOUND)
            return {id: ref_num, type: OBJECT};
        ref_num = get_action_vocab_id(word);
        if (ref_num != WORD_NOT_FOUND)
            return {id: ref_num, type: ACTION};
        // Check for the reservoir magic word.
        if (word.toLowerCase() == game.zzword.toLowerCase())
            return {id: PART, type: ACTION};
        // Check words that are actually numbers.
        if (is_valid_int(word))
            return {id: WORD_EMPTY, type: NUMERIC};
        return {id: WORD_NOT_FOUND, type: NO_WORD_TYPE};
    }

    function tokenize(raw, cmd) {
        /* Be careful about modifying this. We do not want to nuke the speech part or ID from the previous turn. */
        const parts = raw.split(/\s+/).filter(w => w.length > 0);
        const raw0 = parts[0] || "";
        const raw1 = parts[1] || "";
        cmd.word[0] = Object.assign({raw: raw0}, get_vocab_metadata(raw0));
        cmd.word[1] = Object.assign({raw: raw1}, get_vocab_metadata(raw1));
        cmd.state = CMD_TOKENIZED;
    }

    async function get_command_input(command) {
        /* Get user input and map it to a command */
        let input;
        for (;;) {
            input = await get_input();
            if (input === null)
                return false;
            if (word_count(input) > 2) {
                rspeak(TWO_WORDS);
                continue;
            }
            if (input !== "")
                break;
        }
        tokenize(input, command);
        command.state = CMD_GIVEN;
        return true;
    }

    function empty_command_word() {
        return {raw: "", id: WORD_EMPTY, type: NO_WORD_TYPE};
    }

    function new_command() {
        return {part: unknown, word: [empty_command_word(), empty_command_word()], verb: ACT_NULL, obj: NO_OBJECT, state: CMD_EMPTY};
    }

    function clear_command(cmd) {
        /* Resets the state of the command to empty */
        cmd.verb = ACT_NULL;
        cmd.part = unknown;
        game.oldobj = cmd.obj;
        cmd.obj = NO_OBJECT;
        cmd.state = CMD_EMPTY;
    }

    function juggle(object) {
        /*  Juggle an object by picking it up and putting it down again, the purpose
         *  being to get the object to the front of the chain of things at its loc. */
        const i = game.place[object];
        const j = game.fixed[object];
        move(object, i);
        move(object + NOBJECTS, j);
    }

    function move(object, where) {
        /*  Place any object anywhere by picking it up and dropping it.  May
         *  already be toting, in which case the carry is a no-op.  Mustn't
         *  pick up objects which are not at any loc, since carry wants to
         *  remove objects from game.atloc chains. */
        let from;
        if (object > NOBJECTS)
            from = game.fixed[object - NOBJECTS];
        else
            from = game.place[object];
        if (from != LOC_NOWHERE && from != CARRIED)
            carry(object, from);
        drop(object, where);
    }

    function put(object, where, pval) {
        /*  put() is the same as move(), except it returns a value used to set up the
         *  negated game.prop values for the repository objects. */
        move(object, where);
        return stashed(pval);
    }

    function carry(object, where) {
        /*  Start toting an object, removing it from the list of things at its former
         *  location.  Incr holdng unless it was already being toted.  If object>NOBJECTS
         *  (moving "fixed" second loc), don't change game.place or game.holdng. */
        if (object <= NOBJECTS) {
            if (game.place[object] == CARRIED)
                return;
            game.place[object] = CARRIED;
            if (object != BIRD)
                ++game.holdng;
        }
        if (game.atloc[where] == object) {
            game.atloc[where] = game.link[object];
            return;
        }
        let temp = game.atloc[where];
        while (game.link[temp] != object) {
            temp = game.link[temp];
        }
        game.link[temp] = game.link[object];
    }

    function drop(object, where) {
        /*  Place an object at a given loc, prefixing it onto the game.atloc list.  Decr
         *  game.holdng if the object was being toted. */
        if (object > NOBJECTS)
            game.fixed[object - NOBJECTS] = where;
        else {
            if (game.place[object] == CARRIED)
                if (object != BIRD)
                    /* The bird has to be weightless.  This ugly hack (and the
                     * corresponding code in the drop function) brought to you
                     * by the fact that when the bird is caged, we need to be able
                     * to either 'take bird' or 'take cage' and have the right thing
                     * happen. */
                    --game.holdng;
            game.place[object] = where;
        }
        if (where == LOC_NOWHERE || where == CARRIED)
            return;
        game.link[object] = game.atloc[where];
        game.atloc[where] = object;
    }

    function atdwrf(where) {
        /*  Return the index of first dwarf at the given location, zero if no dwarf is
         *  there (or if dwarves not active yet), -1 if all dwarves are dead.  Ignore
         *  the pirate (6th dwarf). */
        let at = 0;
        if (game.dflag < 2)
            return at;
        at = -1;
        for (let i = 1; i <= NDWARVES - 1; i++) {
            if (game.dloc[i] == where)
                return i;
            if (game.dloc[i] != 0)
                at = 0;
        }
        return at;
    }

    /*  Utility routines (setbit, tstbit, set_seed, get_next_lcg_value, randrange) */

    function tstbit(mask, bit) {
        /*  Returns true if the specified bit is set in the mask. */
        return (mask & (1 << bit)) != 0;
    }

    function set_seed(seedval) {
        /* Set the LCG seed */
        game.lcg_x = seedval % LCG_M;
        if (game.lcg_x < 0)
            game.lcg_x = LCG_M + game.lcg_x;
        // once seed is set, we need to generate the Z'ZZZ word
        const letters = [];
        for (let i = 0; i < 5; ++i)
            letters.push(String.fromCharCode(65 + randrange(26)));
        letters[1] = "'";  // force second char to apostrophe
        game.zzword = letters.join("");
    }

    function get_next_lcg_value() {
        /* Return the LCG's current value, and then iterate it. */
        const old_x = game.lcg_x;
        game.lcg_x = (LCG_A * game.lcg_x + LCG_C) % LCG_M;
        return old_x;
    }

    function randrange(range) {
        /* Return a random integer from [0, range). */
        return Math.floor(range * get_next_lcg_value() / LCG_M);
    }

    function state_change(obj, state) {
        /* Object must have a change-message list for this to be useful; only some do */
        game.prop[obj] = state;
        pspeak(obj, change, true, state);
    }



    /*  Main-loop routines, ported from main.c */

    async function checkhints() {
        /*  Check if this loc is eligible for any hints.  If been here long
         *  enough, display.  Ignore "HINTS" < 4 (special stuff, see database
         *  notes). */
        if (conditions[game.loc] >= game.conds) {
            for (let hint = 0; hint < NHINTS; hint++) {
                if (game.hinted[hint])
                    continue;
                if (!cndbit(game.loc, hint + 1 + COND_HBASE))
                    game.hintlc[hint] = -1;
                ++game.hintlc[hint];
                /*  Come here if he's been long enough at required loc(s) for some
                 *  unused hint. */
                if (game.hintlc[hint] >= hints[hint].turns) {
                    let i;
                    switch (hint) {
                    case 0:
                        /* cave */
                        if (game.prop[GRATE] == GRATE_CLOSED && !here(KEYS))
                            break;
                        game.hintlc[hint] = 0;
                        return;
                    case 1:  /* bird */
                        if (game.place[BIRD] == game.loc && toting(ROD) && game.oldobj == BIRD)
                            break;
                        return;
                    case 2:  /* snake */
                        if (here(SNAKE) && !here(BIRD))
                            break;
                        game.hintlc[hint] = 0;
                        return;
                    case 3:  /* maze */
                        if (game.atloc[game.loc] == NO_OBJECT &&
                            game.atloc[game.oldloc] == NO_OBJECT &&
                            game.atloc[game.oldlc2] == NO_OBJECT &&
                            game.holdng > 1)
                            break;
                        game.hintlc[hint] = 0;
                        return;
                    case 4:  /* dark */
                        if (game.prop[EMERALD] != STATE_NOTFOUND && game.prop[PYRAMID] == STATE_NOTFOUND)
                            break;
                        game.hintlc[hint] = 0;
                        return;
                    case 5:  /* witt */
                        break;
                    case 6:  /* urn */
                        if (game.dflag == 0)
                            break;
                        game.hintlc[hint] = 0;
                        return;
                    case 7:  /* woods */
                        if (game.atloc[game.loc] == NO_OBJECT &&
                            game.atloc[game.oldloc] == NO_OBJECT &&
                            game.atloc[game.oldlc2] == NO_OBJECT)
                            break;
                        return;
                    case 8:  /* ogre */
                        i = atdwrf(game.loc);
                        if (i < 0) {
                            game.hintlc[hint] = 0;
                            return;
                        }
                        if (here(OGRE) && i == 0)
                            break;
                        return;
                    case 9:  /* jade */
                        if (game.tally == 1 && game.prop[JADE] < 0)
                            break;
                        game.hintlc[hint] = 0;
                        return;
                    default:
                        bug("HINT_NUMBER_EXCEEDS_GOTO_LIST");
                    }

                    /* Fall through to hint display */
                    game.hintlc[hint] = 0;
                    if (!(await yes(hints[hint].question, arbitrary_messages[NO_MESSAGE], arbitrary_messages[OK_MAN])))
                        return;
                    rspeak(HINT_COST, hints[hint].penalty, hints[hint].penalty);
                    game.hinted[hint] = await yes(arbitrary_messages[WANT_HINT], hints[hint].hint, arbitrary_messages[OK_MAN]);
                    if (game.hinted[hint] && game.limit > WARNTIME)
                        game.limit += WARNTIME * hints[hint].penalty;
                }
            }
        }
    }

    function spotted_by_pirate(i) {
        if (i != PIRATE)
            return false;

        /*  The pirate's spotted him.  Pirate leaves him alone once we've
         *  found chest.  K counts if a treasure is here.  If not, and
         *  tally=1 for an unseen chest, let the pirate be spotted.  Note
         *  that game.place[CHEST] = LOC_NOWHERE might mean that he's thrown
         *  it to the troll, but in that case he's seen the chest
         *  (game.prop[CHEST] == STATE_FOUND). */
        if (game.loc == game.chloc ||
            game.prop[CHEST] != STATE_NOTFOUND)
            return true;
        let snarfed = 0;
        let movechest = false, robplayer = false;
        for (let treasure = 1; treasure <= NOBJECTS; treasure++) {
            if (!objects[treasure].is_treasure)
                continue;
            /*  Pirate won't take pyramid from plover room or dark room (too easy!). */
            if (treasure == PYRAMID && (game.loc == objects[PYRAMID].plac ||
                                        game.loc == objects[EMERALD].plac)) {
                continue;
            }
            if (toting(treasure) || here(treasure))
                ++snarfed;
            if (toting(treasure)) {
                movechest = true;
                robplayer = true;
            }
        }
        /* Force chest placement before player finds last treasure */
        if (game.tally == 1 && snarfed == 0 && game.place[CHEST] == LOC_NOWHERE && here(LAMP) && game.prop[LAMP] == LAMP_BRIGHT) {
            rspeak(PIRATE_SPOTTED);
            movechest = true;
        }
        /* Do things in this order (chest move before robbery) so chest is listed last at the maze location. */
        if (movechest) {
            move(CHEST, game.chloc);
            move(MESSAG, game.chloc2);
            game.dloc[PIRATE] = game.chloc;
            game.odloc[PIRATE] = game.chloc;
            game.dseen[PIRATE] = false;
        } else {
            /* You might get a hint of the pirate's presence even if the chest doesn't move... */
            if (game.odloc[PIRATE] != game.dloc[PIRATE] && pct(20))
                rspeak(PIRATE_RUSTLES);
        }
        if (robplayer) {
            rspeak(PIRATE_POUNCES);
            for (let treasure = 1; treasure <= NOBJECTS; treasure++) {
                if (!objects[treasure].is_treasure)
                    continue;
                if (!(treasure == PYRAMID && (game.loc == objects[PYRAMID].plac ||
                                              game.loc == objects[EMERALD].plac))) {
                    if (at(treasure) && game.fixed[treasure] == IS_FREE)
                        carry(treasure, game.loc);
                    if (toting(treasure))
                        drop(treasure, game.chloc);
                }
            }
        }
        return true;
    }

    function dwarfmove() {
        /* Dwarves move.  Return true if player survives, false if he dies. */
        let kk, stick, attack;
        const tk = new Array(22).fill(0);

        /*  Dwarf stuff.  See earlier comments for description of variables.  Remember sixth dwarf
         *  is pirate and is thus very different except for motion rules.
         *
         *  First off, don't let the dwarves follow him into a pit or a wall.  Activate the whole
         *  mess the first time he gets as far as the Hall of Mists (what indeep() tests).  If
         *  game.newloc is forbidden to pirate (in particular, if it's beyond the troll bridge),
         *  bypass dwarf stuff.  That way pirate can't steal return toll, and dwarves can't meet
         *  the bear.  Also means dwarves won't follow him into dead end in maze, but c'est la vie.
         *  They'll wait for him outside the dead end. */
        if (game.loc == LOC_NOWHERE ||
            forced(game.loc) ||
            cndbit(game.newloc, COND_NOARRR))
            return true;

        /* Dwarf activity level ratchets up */
        if (game.dflag == 0) {
            if (indeep(game.loc))
                game.dflag = 1;
            return true;
        }

        /*  When we encounter the first dwarf, we kill 0, 1, or 2 of the 5 dwarves.  If any of the
         *  survivors is at game.loc, replace him with the alternate. */
        if (game.dflag == 1) {
            if (!indeep(game.loc) ||
                (pct(95) && (!cndbit(game.loc, COND_NOBACK) ||
                             pct(85))))
                return true;
            game.dflag = 2;
            for (let i = 1; i <= 2; i++) {
                const j = 1 + randrange(NDWARVES - 1);
                if (pct(50))
                    game.dloc[j] = 0;
            }

            /* Alternate initial loc for dwarf, in case one of them starts out on top of the adventurer. */
            for (let i = 1; i <= NDWARVES - 1; i++) {
                if (game.dloc[i] == game.loc)
                    game.dloc[i] = DALTLC;
                game.odloc[i] = game.dloc[i];
            }
            rspeak(DWARF_RAN);
            drop(AXE, game.loc);
            return true;
        }

        /*  Things are in full swing.  Move each dwarf at random, except if he's seen us he sticks
         *  with us.  Dwarves stay deep inside.  If wandering at random, they don't back up unless
         *  there's no alternative.  If they don't have to move, they attack.  And, of course, dead
         *  dwarves don't do much of anything. */
        game.dtotal = 0;
        attack = 0;
        stick = 0;
        for (let i = 1; i <= NDWARVES; i++) {
            if (game.dloc[i] == 0)
                continue;
            /*  Fill tk array with all the places this dwarf might go. */
            let j = 1;
            kk = tkey[game.dloc[i]];
            if (kk != 0)
                do {
                    const desttype = travel[kk].desttype;
                    game.newloc = travel[kk].destval;
                    /* Have we avoided a dwarf encounter? */
                    if (desttype != dest_goto)
                        continue;
                    else if (!indeep(game.newloc))
                        continue;
                    else if (game.newloc == game.odloc[i])
                        continue;
                    else if (j > 1 && game.newloc == tk[j - 1])
                        continue;
                    else if (j >= tk.length - 1)
                        /* This can't actually happen. */
                        continue;
                    else if (game.newloc == game.dloc[i])
                        continue;
                    else if (forced(game.newloc))
                        continue;
                    else if (i == PIRATE && cndbit(game.newloc, COND_NOARRR))
                        continue;
                    else if (travel[kk].nodwarves)
                        continue;
                    tk[j++] = game.newloc;
                } while (!travel[kk++].stop);
            tk[j] = game.odloc[i];
            if (j >= 2)
                --j;
            j = 1 + randrange(j);
            game.odloc[i] = game.dloc[i];
            game.dloc[i] = tk[j];
            game.dseen[i] = (game.dseen[i] && indeep(game.loc)) ||
                            (game.dloc[i] == game.loc ||
                             game.odloc[i] == game.loc);
            if (!game.dseen[i])
                continue;
            game.dloc[i] = game.loc;
            if (spotted_by_pirate(i))
                continue;
            /* This threatening little dwarf is in the room with him! */
            ++game.dtotal;
            if (game.odloc[i] == game.dloc[i]) {
                ++attack;
                if (game.knfloc >= 0)
                    game.knfloc = game.loc;
                if (randrange(1000) < 95 * (game.dflag - 2))
                    ++stick;
            }
        }

        /*  Now we know what's happening.  Let's tell the poor sucker about it. */
        if (game.dtotal == 0)
            return true;
        rspeak(game.dtotal == 1 ? DWARF_SINGLE : DWARF_PACK, game.dtotal);
        if (attack == 0)
            return true;
        if (game.dflag == 2)
            game.dflag = 3;
        if (attack > 1) {
            rspeak(THROWN_KNIVES, attack);
            rspeak(stick > 1 ? MULTIPLE_HITS : (stick == 1 ? ONE_HIT : NONE_HIT), stick);
        } else {
            rspeak(KNIFE_THROWN);
            rspeak(stick ? GETS_YOU : MISSES_YOU);
        }
        if (stick == 0)
            return true;
        game.oldlc2 = game.loc;
        return false;
    }

    async function croak() {
        /*  "You're dead, Jim."
         *
         *  If the current loc is zero, it means the clown got himself killed.  We'll allow this
         *  maxdie times.  NDEATHS is automatically set based on the number of snide messages
         *  available.  Each death results in a message (obituaries[n]) which offers
         *  reincarnation; if accepted, this results in message obituaries[0], obituaries[2], etc.
         *  The last time, if he wants another chance, he gets a snide remark as we exit.  When
         *  reincarnated, all objects being carried get dropped at game.oldlc2 (presumably the last
         *  place prior to being killed) without change of props.  The loop runs backwards to
         *  assure that the bird is dropped before the cage.  The lamp is a special case (it
         *  wouldn't do to leave it in the cave). It is turned off and left outside the building
         *  (only if he was carrying it, of course).  He himself is left inside the building (and
         *  heaven help him if he tries to xyzzy back into the cave without the lamp!).
         *  game.oldloc is zapped so he can't just "retreat". */
        const query = obituaries[game.numdie].query;
        const yes_response = obituaries[game.numdie].yes_response;

        ++game.numdie;

        if (game.closng) {
            /*  He died during closing time.  No resurrection.  Tally up a death and exit. */
            rspeak(DEATH_CLOSING);
            terminate(endgame);
        } else if (!(await yes(query, yes_response, arbitrary_messages[OK_MAN]))
                   || game.numdie == NDEATHS) {
            /* Player is asked if he wants to try again. If not, or if he's already used all of
             * his lives, we end the game */
            terminate(endgame);
        } else {
            /* If player wishes to continue, we empty the liquids in the user's inventory, turn
             * off the lamp, and drop all items where he died. */
            game.place[WATER] = game.place[OIL] = LOC_NOWHERE;
            if (toting(LAMP))
                game.prop[LAMP] = LAMP_DARK;
            for (let j = 1; j <= NOBJECTS; j++) {
                const i = NOBJECTS + 1 - j;
                if (toting(i)) {
                    /* Always leave lamp where it's accessible aboveground */
                    drop(i, (i == LAMP) ? LOC_START : game.oldlc2);
                }
            }
            game.oldloc = game.loc = game.newloc = LOC_BUILDING;
        }
    }

    function describe_location() {
        /* Describe the location to the user */
        let msg = locations[game.loc].small;

        if (mod(game.abbrev[game.loc], game.abbnum) == 0 ||
            msg === null)
            msg = locations[game.loc].big;

        if (!forced(game.loc) && dark(game.loc)) {
            msg = arbitrary_messages[PITCH_DARK];
        }

        if (toting(BEAR))
            rspeak(TAME_BEAR);

        speak(msg);

        if (game.loc == LOC_Y2 && pct(25) && !game.closng)
            rspeak(SAYS_PLUGH);
    }

    function traveleq(a, b) {
        /* Are two travel entries equal for purposes of skip after failed condition? */
        return (travel[a].condtype == travel[b].condtype)
            && (travel[a].condarg1 == travel[b].condarg1)
            && (travel[a].condarg2 == travel[b].condarg2)
            && (travel[a].desttype == travel[b].desttype)
            && (travel[a].destval == travel[b].destval);
    }

    async function playermove(motion) {
        /*  Given the current location in "game.loc", and a motion verb number in "motion", put
         *  the new location in "game.newloc".  The current loc is saved in "game.oldloc" in case
         *  he wants to retreat.  The current game.oldloc is saved in game.oldlc2, in case he
         *  dies.  (if he does, game.newloc will be limbo, and game.oldloc will be what killed
         *  him, so we need game.oldlc2, which is the last place he was safe.) */
        let scratchloc, travel_entry = tkey[game.loc];
        game.newloc = game.loc;
        if (travel_entry == 0)
            bug("LOCATION_HAS_NO_TRAVEL_ENTRIES");
        if (motion == NUL)
            return;
        else if (motion == BACK) {
            /*  Handle "go back".  Look for verb which goes from game.loc to game.oldloc, or to
             *  game.oldlc2 If game.oldloc has forced-motion.  te_tmp saves entry -> forced loc
             *  -> previous loc. */
            motion = game.oldloc;
            if (forced(motion))
                motion = game.oldlc2;
            game.oldlc2 = game.oldloc;
            game.oldloc = game.loc;
            if (cndbit(game.loc, COND_NOBACK)) {
                rspeak(TWIST_TURN);
                return;
            }
            if (motion == game.loc) {
                rspeak(FORGOT_PATH);
                return;
            }

            let te_tmp = 0;
            for (;;) {
                const desttype = travel[travel_entry].desttype;
                scratchloc = travel[travel_entry].destval;
                if (desttype != dest_goto || scratchloc != motion) {
                    if (desttype == dest_goto) {
                        if (forced(scratchloc) && travel[tkey[scratchloc]].destval == motion)
                            te_tmp = travel_entry;
                    }
                    if (!travel[travel_entry].stop) {
                        ++travel_entry;  /* go to next travel entry for this location */
                        continue;
                    }
                    /* we've reached the end of travel entries for game.loc */
                    travel_entry = te_tmp;
                    if (travel_entry == 0) {
                        rspeak(NOT_CONNECTED);
                        return;
                    }
                }

                motion = travel[travel_entry].motion;
                travel_entry = tkey[game.loc];
                break; /* fall through to ordinary travel */
            }
        } else if (motion == LOOK) {
            /*  Look.  Can't give more detail.  Pretend it wasn't dark (though it may now be
             *  dark) so he won't fall into a pit while staring into the gloom. */
            if (game.detail < 3)
                rspeak(NO_MORE_DETAIL);
            ++game.detail;
            game.wzdark = false;
            game.abbrev[game.loc] = 0;
            return;
        } else if (motion == CAVE) {
            /*  Cave.  Different messages depending on whether above ground. */
            rspeak((outsid(game.loc) && game.loc != LOC_GRATE) ? FOLLOW_STREAM : NEED_DETAIL);
            return;
        } else {
            /* none of the specials */
            game.oldlc2 = game.oldloc;
            game.oldloc = game.loc;
        }

        /* Look for a way to fulfil the motion verb passed in - travel_entry indexes the
         * beginning of the motion entries for here (game.loc). */
        for (;;) {
            if (T_TERMINATE(travel[travel_entry]) ||
                travel[travel_entry].motion == motion)
                break;
            if (travel[travel_entry].stop) {
                /*  Couldn't find an entry matching the motion word passed in.  Various messages
                 *  depending on word given. */
                switch (motion) {
                case EAST:
                case WEST:
                case SOUTH:
                case NORTH:
                case NE:
                case NW:
                case SW:
                case SE:
                case UP:
                case DOWN:
                    rspeak(BAD_DIRECTION);
                    break;
                case FORWARD:
                case LEFT:
                case RIGHT:
                    rspeak(UNSURE_FACING);
                    break;
                case OUTSIDE:
                case INSIDE:
                    rspeak(NO_INOUT_HERE);
                    break;
                case XYZZY:
                case PLUGH:
                    rspeak(NOTHING_HAPPENS);
                    break;
                case CRAWL:
                    rspeak(WHICH_WAY);
                    break;
                default:
                    rspeak(CANT_APPLY);
                }
                return;
            }
            ++travel_entry;
        }

        /* (ESR) We've found a destination that goes with the motion verb.  Next we need to check
         * any conditional(s) on this destination, and possibly on following entries. */
        for (;;) { /* L12 loop */
            for (;;) {
                const condtype = travel[travel_entry].condtype;
                const condarg1 = travel[travel_entry].condarg1;
                const condarg2 = travel[travel_entry].condarg2;
                if (cond_order[condtype] < cond_order[cond_not]) {
                    /* YAML N and [pct N] conditionals */
                    if (condtype == cond_goto || condtype == cond_pct) {
                        if (condarg1 == 0 ||
                            pct(condarg1))
                            break;
                        /* else fall through */
                    }
                    /* YAML [with OBJ] clause */
                    else if (toting(condarg1) ||
                             (condtype == cond_with && at(condarg1)))
                        break;
                    /* else fall through to check [not OBJ STATE] */
                } else if (game.prop[condarg1] != condarg2)
                    break;

                /* We arrive here on conditional failure.  Skip to next non-matching destination */
                let te_tmp = travel_entry;
                do {
                    if (travel[te_tmp].stop)
                        bug("CONDITIONAL_TRAVEL_ENTRY_WITH_NO_ALTERATION");
                    ++te_tmp;
                } while (traveleq(travel_entry, te_tmp));
                travel_entry = te_tmp;
            }

            /* Found an eligible rule, now execute it */
            const desttype = travel[travel_entry].desttype;
            game.newloc = travel[travel_entry].destval;
            if (desttype == dest_goto)
                return;

            if (desttype == dest_speak) {
                /* Execute a speak rule */
                rspeak(game.newloc);
                game.newloc = game.loc;
                return;
            } else {
                switch (game.newloc) {
                case 1:
                    /* Special travel 1.  Plover-alcove passage.  Can carry only emerald.  Note:
                     * travel table must include "useless" entries going through passage, which
                     * can never be used for actual motion, but can be spotted by "go back". */
                    game.newloc = (game.loc == LOC_PLOVER)
                                  ? LOC_ALCOVE
                                  : LOC_PLOVER;
                    if (game.holdng > 1 ||
                        (game.holdng == 1 && !toting(EMERALD))) {
                        game.newloc = game.loc;
                        rspeak(MUST_DROP);
                    }
                    return;
                case 2: {
                    /* Special travel 2.  Plover transport.  Drop the emerald (only use special
                     * travel if toting it), so he's forced to use the plover-passage to get it
                     * out.  Having dropped it, go back and pretend he wasn't carrying it after
                     * all. */
                    drop(EMERALD, game.loc);
                    let te_tmp = travel_entry;
                    do {
                        if (travel[te_tmp].stop)
                            bug("CONDITIONAL_TRAVEL_ENTRY_WITH_NO_ALTERATION");
                        ++te_tmp;
                    } while (traveleq(travel_entry, te_tmp));
                    travel_entry = te_tmp;
                    continue; /* goto L12 */
                }
                case 3:
                    /* Special travel 3.  Troll bridge.  Must be done only as special motion so
                     * that dwarves won't wander across and encounter the bear.  (They won't
                     * follow the player there because that region is forbidden to the pirate.)
                     * If game.prop[TROLL]=TROLL_PAIDONCE, he's crossed since paying, so step out
                     * and block him.  (standard travel entries check for
                     * game.prop[TROLL]=TROLL_UNPAID.)  Special stuff for bear. */
                    if (game.prop[TROLL] == TROLL_PAIDONCE) {
                        pspeak(TROLL, look, true, TROLL_PAIDONCE);
                        game.prop[TROLL] = TROLL_UNPAID;
                        destroy(TROLL2);
                        move(TROLL2 + NOBJECTS, IS_FREE);
                        move(TROLL, objects[TROLL].plac);
                        move(TROLL + NOBJECTS, objects[TROLL].fixd);
                        juggle(CHASM);
                        game.newloc = game.loc;
                        return;
                    } else {
                        game.newloc = objects[TROLL].plac + objects[TROLL].fixd - game.loc;
                        if (game.prop[TROLL] == TROLL_UNPAID)
                            game.prop[TROLL] = TROLL_PAIDONCE;
                        if (!toting(BEAR))
                            return;
                        state_change(CHASM, BRIDGE_WRECKED);
                        game.prop[TROLL] = TROLL_GONE;
                        drop(BEAR, game.newloc);
                        game.fixed[BEAR] = IS_FIXED;
                        game.prop[BEAR] = BEAR_DEAD;
                        game.oldlc2 = game.newloc;
                        await croak();
                        return;
                    }
                default:
                    bug("SPECIAL_TRAVEL_500_GT_L_GT_300_EXCEEDS_GOTO_LIST");
                }
            }
        }
    }

    function lampcheck() {
        /* Check game limit and lamp timers */
        if (game.prop[LAMP] == LAMP_BRIGHT)
            --game.limit;

        /*  Another way we can force an end to things is by having the lamp give out.  When it
         *  gets close, we come here to warn him.  First following arm checks if the lamp and
         *  fresh batteries are here, in which case we replace the batteries and continue.  Second
         *  is for other cases of lamp dying.  Even after it goes out, he can explore outside for
         *  a while if desired. */
        if (game.limit <= WARNTIME) {
            if (here(BATTERY) && game.prop[BATTERY] == FRESH_BATTERIES && here(LAMP)) {
                rspeak(REPLACE_BATTERIES);
                game.prop[BATTERY] = DEAD_BATTERIES;
                game.limit += BATTERYLIFE;
                game.lmwarn = false;
            } else if (!game.lmwarn && here(LAMP)) {
                game.lmwarn = true;
                if (game.prop[BATTERY] == DEAD_BATTERIES)
                    rspeak(MISSING_BATTERIES);
                else if (game.place[BATTERY] == LOC_NOWHERE)
                    rspeak(LAMP_DIM);
                else
                    rspeak(GET_BATTERIES);
            }
        }
        if (game.limit == 0) {
            game.limit = -1;
            game.prop[LAMP] = LAMP_DARK;
            if (here(LAMP))
                rspeak(LAMP_OUT);
        }
    }

    function closecheck() {
        /*  Handle the closing of the cave.  The cave closes "clock1" turns after the last
         *  treasure has been located (including the pirate's chest, which may of course never
         *  show up).  Note that the treasures need not have been taken yet, just located.  Hence
         *  clock1 must be large enough to get out of the cave (it only ticks while inside the
         *  cave).  When it hits zero, we branch to 10000 to start closing the cave, and then sit
         *  back and wait for him to try to get out.  If he doesn't within clock2 turns, we close
         *  the cave; if he does try, we assume he panics, and give him a few additional turns to
         *  get frantic before we close.  When clock2 hits zero, we transport him into the final
         *  puzzle. */

        /* If a turn threshold has been met, apply penalties and tell the player about it. */
        for (let i = 0; i < NTHRESHOLDS; ++i) {
            if (game.turns == turn_thresholds[i].threshold + 1) {
                game.trnluz += turn_thresholds[i].point_loss;
                speak(turn_thresholds[i].message);
            }
        }

        /*  Don't tick game.clock1 unless well into cave (and not at Y2). */
        if (game.tally == 0 && indeep(game.loc) && game.loc != LOC_Y2)
            --game.clock1;

        /*  When the first warning comes, we lock the grate, destroy the bridge, kill all the
         *  dwarves (and the pirate), remove the troll and bear (unless dead), and set "closng" to
         *  true.  Leave the dragon; too much trouble to move it.  From now until clock2 runs
         *  out, he cannot unlock the grate, move to any location outside the cave, or create the
         *  bridge.  Nor can he be resurrected if he dies. */
        if (game.clock1 == 0) {
            game.prop[GRATE] = GRATE_CLOSED;
            game.prop[FISSURE] = UNBRIDGED;
            for (let i = 1; i <= NDWARVES; i++) {
                game.dseen[i] = false;
                game.dloc[i] = LOC_NOWHERE;
            }
            destroy(TROLL);
            move(TROLL + NOBJECTS, IS_FREE);
            move(TROLL2, objects[TROLL].plac);
            move(TROLL2 + NOBJECTS, objects[TROLL].fixd);
            juggle(CHASM);
            if (game.prop[BEAR] != BEAR_DEAD)
                destroy(BEAR);
            game.prop[CHAIN] = CHAIN_HEAP;
            game.fixed[CHAIN] = IS_FREE;
            game.prop[AXE] = AXE_HERE;
            game.fixed[AXE] = IS_FREE;
            rspeak(CAVE_CLOSING);
            game.clock1 = -1;
            game.closng = true;
            return game.closed;
        } else if (game.clock1 < 0)
            --game.clock2;
        if (game.clock2 == 0) {
            /*  Once he's panicked, and clock2 has run out, we come here to set up the storage
             *  room.  The room has two locs, hardwired as LOC_NE and LOC_SW.  At the ne end, we
             *  place empty bottles, a nursery of plants, a bed of oysters, a pile of lamps, rods
             *  with stars, sleeping dwarves, and him.  At the sw end we place grate over
             *  treasures, snake pit, covey of caged birds, more rods, and pillows.  A mirror
             *  stretches across one wall.  We also drop all other objects he might be carrying
             *  (lest he have some which could cause trouble, such as the keys).  We describe the
             *  flash of light and trundle back. */
            game.prop[BOTTLE] = put(BOTTLE, LOC_NE, EMPTY_BOTTLE);
            game.prop[PLANT] = put(PLANT, LOC_NE, PLANT_THIRSTY);
            game.prop[OYSTER] = put(OYSTER, LOC_NE, STATE_FOUND);
            game.prop[LAMP] = put(LAMP, LOC_NE, LAMP_DARK);
            game.prop[ROD] = put(ROD, LOC_NE, STATE_FOUND);
            game.prop[DWARF] = put(DWARF, LOC_NE, 0);
            game.loc = LOC_NE;
            game.oldloc = LOC_NE;
            game.newloc = LOC_NE;
            /*  Leave the grate with normal (non-negative) property.  Reuse sign. */
            put(GRATE, LOC_SW, 0);
            put(SIGN, LOC_SW, 0);
            game.prop[SIGN] = ENDGAME_SIGN;
            game.prop[SNAKE] = put(SNAKE, LOC_SW, SNAKE_CHASED);
            game.prop[BIRD] = put(BIRD, LOC_SW, BIRD_CAGED);
            game.prop[CAGE] = put(CAGE, LOC_SW, STATE_FOUND);
            game.prop[ROD2] = put(ROD2, LOC_SW, STATE_FOUND);
            game.prop[PILLOW] = put(PILLOW, LOC_SW, STATE_FOUND);

            game.prop[MIRROR] = put(MIRROR, LOC_NE, STATE_FOUND);
            game.fixed[MIRROR] = LOC_SW;

            for (let i = 1; i <= NOBJECTS; i++) {
                if (toting(i))
                    destroy(i);
            }

            rspeak(CAVE_CLOSED);
            game.closed = true;
            return game.closed;
        }

        lampcheck();
        return false;
    }

    function listobjects() {
        /*  Print out descriptions of objects at this location.  If not closing and property
         *  value is negative, tally off another treasure.  Rug is special case; once seen, its
         *  game.prop is RUG_DRAGON (dragon on it) till dragon is killed.  Similarly for chain;
         *  game.prop is initially CHAINING_BEAR (locked to bear).  These hacks are because
         *  game.prop=0 is needed to get full score. */
        if (!dark(game.loc)) {
            ++game.abbrev[game.loc];
            for (let i = game.atloc[game.loc]; i != 0; i = game.link[i]) {
                let obj = i;
                if (obj > NOBJECTS)
                    obj = obj - NOBJECTS;
                if (obj == STEPS && toting(NUGGET))
                    continue;
                if (game.prop[obj] < 0) {
                    if (game.closed)
                        continue;
                    game.prop[obj] = STATE_FOUND;
                    if (obj == RUG)
                        game.prop[RUG] = RUG_DRAGON;
                    if (obj == CHAIN)
                        game.prop[CHAIN] = CHAINING_BEAR;
                    --game.tally;
                }
                let kk = game.prop[obj];
                if (obj == STEPS)
                    kk = (game.loc == game.fixed[STEPS])
                         ? STEPS_UP
                         : STEPS_DOWN;
                pspeak(obj, look, true, kk);
            }
        }
    }

    function preprocess_command(command) {
        /* Pre-processes a command input to see if we need to tease out a few specific cases:
         * - "enter water" or "enter stream": weird specific case that gets the user wet, and
         *   then kicks us back to get another command
         * - <object> <verb>: irregular form of input, but should be allowed. We switch back to
         *   <verb> <object> form for further processing.
         * - "grate": if in location with grate, we move to that grate. If we're in a number of
         *   other places, we move to the entrance.
         * - "water plant", "oil plant", "water door", "oil door": change to "pour water" or
         *   "pour oil" based on context
         * - "cage bird": if bird is present, we change to "carry bird"
         *
         * Returns true if pre-processing is complete, and we're ready to move to the primary
         * command processing, false otherwise. */
        if (command.word[0].type == MOTION && command.word[0].id == ENTER
            && (command.word[1].id == STREAM || command.word[1].id == WATER)) {
            if (liqloc(game.loc) == WATER)
                rspeak(FEET_WET);
            else
                rspeak(WHERE_QUERY);
        } else {
            if (command.word[0].type == OBJECT) {
                /* From OV to VO form */
                if (command.word[1].type == ACTION) {
                    const stage = command.word[0];
                    command.word[0] = command.word[1];
                    command.word[1] = stage;
                }

                if (command.word[0].id == GRATE) {
                    command.word[0] = Object.assign({}, command.word[0], {type: MOTION});
                    if (game.loc == LOC_START ||
                        game.loc == LOC_VALLEY ||
                        game.loc == LOC_SLIT) {
                        command.word[0].id = DEPRESSION;
                    }
                    if (game.loc == LOC_COBBLE ||
                        game.loc == LOC_DEBRIS ||
                        game.loc == LOC_AWKWARD ||
                        game.loc == LOC_BIRD ||
                        game.loc == LOC_PITTOP) {
                        command.word[0].id = ENTRANCE;
                    }
                }
                if ((command.word[0].id == WATER || command.word[0].id == OIL) &&
                    (command.word[1].id == PLANT || command.word[1].id == DOOR)) {
                    if (at(command.word[1].id)) {
                        command.word[1] = command.word[0];
                        command.word[0] = {raw: "pour", id: POUR, type: ACTION};
                    }
                }
                if (command.word[0].id == CAGE && command.word[1].id == BIRD && here(CAGE) && here(BIRD)) {
                    command.word[0] = Object.assign({}, command.word[0], {id: CARRY, type: ACTION});
                }
            }

            /* If no word type is given for the first word, we assume it's a motion. */
            if (command.word[0].type == NO_WORD_TYPE)
                command.word[0] = Object.assign({}, command.word[0], {type: MOTION});

            command.state = CMD_PREPROCESSED;
            return true;
        }
        return false;
    }

    async function do_move() {
        /* Actually execute the move to the new location and dwarf movement */

        /*  Can't leave cave once it's closing (except by main office). */
        if (outsid(game.newloc) && game.newloc != 0 && game.closng) {
            rspeak(EXIT_CLOSED);
            game.newloc = game.loc;
            if (!game.panic)
                game.clock2 = PANICTIME;
            game.panic = true;
        }

        /*  See if a dwarf has seen him and has come from where he wants to go.  If so, the
         *  dwarf's blocking his way.  If coming from place forbidden to pirate (dwarves rooted in
         *  place) let him get out (and attacked). */
        if (game.newloc != game.loc && !forced(game.loc) && !cndbit(game.loc, COND_NOARRR)) {
            for (let i = 1; i <= NDWARVES - 1; i++) {
                if (game.odloc[i] == game.newloc && game.dseen[i]) {
                    game.newloc = game.loc;
                    rspeak(DWARF_BLOCK);
                    break;
                }
            }
        }
        game.loc = game.newloc;

        if (!dwarfmove())
            await croak();

        if (game.loc == LOC_NOWHERE)
            await croak();

        /* The easiest way to get killed is to fall into a pit in pitch darkness. */
        if (!forced(game.loc) && dark(game.loc) && game.wzdark && pct(35)) {
            rspeak(PIT_FALL);
            game.oldlc2 = game.loc;
            await croak();
            return false;
        }

        return true;
    }

    const command = new_command();  // the C code keeps this as a static variable

    async function do_command() {
        /* Get and execute a command */
        clear_command(command);

        /* Describe the current location and (maybe) get next command. */
        while (command.state != CMD_EXECUTED) {
            describe_location();

            if (forced(game.loc)) {
                await playermove(HERE);
                return true;
            }

            listobjects();

            /* Command not yet given; keep getting commands from user until valid command is both
             * given and executed. */
            clear_command(command);
            while (command.state <= CMD_GIVEN) {

                if (game.closed) {
                    /*  If closing time, check for any objects being toted with game.prop < 0 and
                     *  stash them.  This way objects won't be described until they've been
                     *  picked up and put down separate from their respective piles. */
                    if (game.prop[OYSTER] < 0 && toting(OYSTER))
                        pspeak(OYSTER, look, true, 1);
                    for (let i = 1; i <= NOBJECTS; i++) {
                        if (toting(i) && game.prop[i] < 0)
                            game.prop[i] = -1 - game.prop[i];
                    }
                }

                /* Check to see if the room is dark. If the knife is here, and it's dark, the
                 * knife permanently disappears */
                game.wzdark = dark(game.loc);
                if (game.knfloc != LOC_NOWHERE && game.knfloc != game.loc)
                    game.knfloc = LOC_NOWHERE;

                /* Check some for hints, get input from user, increment turn, and pre-process
                 * commands. Keep going until pre-processing is done. */
                while (command.state < CMD_PREPROCESSED) {
                    await checkhints();

                    /* Get command input from user */
                    if (!(await get_command_input(command)))
                        return false;

                    ++game.turns;
                    preprocess_command(command);
                }

                /* check if game is closed, and exit if it is */
                if (closecheck())
                    return true;

                /* loop until all words in command are procesed */
                while (command.state == CMD_PREPROCESSED) {
                    command.state = CMD_PROCESSING;

                    if (command.word[0].id == WORD_NOT_FOUND) {
                        /* Gee, I don't understand. */
                        sspeak(DONT_KNOW, command.word[0].raw);
                        clear_command(command);
                        continue;
                    }

                    /* Give user hints of shortcuts */
                    if (command.word[0].raw.toLowerCase() == "west") {
                        if (++game.iwest == 10)
                            rspeak(W_IS_WEST);
                    }
                    if (command.word[0].raw.toLowerCase() == "go" && command.word[1].id != WORD_EMPTY) {
                        if (++game.igo == 10)
                            rspeak(GO_UNNEEDED);
                    }

                    switch (command.word[0].type) {
                    case MOTION:
                        await playermove(command.word[0].id);
                        command.state = CMD_EXECUTED;
                        continue;
                    case OBJECT:
                        command.part = unknown;
                        command.obj = command.word[0].id;
                        break;
                    case ACTION:
                        if (command.word[1].type == NUMERIC)
                            command.part = transitive;
                        else
                            command.part = intransitive;
                        command.verb = command.word[0].id;
                        break;
                    case NUMERIC:
                        if (!settings.oldstyle) {
                            sspeak(DONT_KNOW, command.word[0].raw);
                            clear_command(command);
                            continue;
                        }
                        break;
                    default:
                        bug("VOCABULARY_TYPE_N_OVER_1000_NOT_BETWEEN_0_AND_3");
                    }

                    switch (await action(command)) {
                    case GO_TERMINATE:
                        command.state = CMD_EXECUTED;
                        break;
                    case GO_MOVE:
                        await playermove(NUL);
                        command.state = CMD_EXECUTED;
                        break;
                    case GO_WORD2:
                        /* Get second word for analysis. */
                        command.word[0] = command.word[1];
                        command.word[1] = empty_command_word();
                        command.state = CMD_PREPROCESSED;
                        break;
                    case GO_UNKNOWN: {
                        /*  Random intransitive verbs come here.  Clear obj just in case (see attack()). */
                        const raw = command.word[0].raw;
                        const shown = raw.charAt(0).toUpperCase() + raw.slice(1);
                        sspeak(DO_WHAT, shown);
                        command.obj = NO_OBJECT;

                        /* object cleared; we need to go back to the preprocessing step */
                        command.state = CMD_GIVEN;
                        break;
                    }
                    case GO_CHECKHINT:
                        command.state = CMD_GIVEN;
                        break;
                    case GO_DWARFWAKE:
                        /*  Oh dear, he's disturbed the dwarves. */
                        rspeak(DWARVES_AWAKEN);
                        terminate(endgame);
                        break;
                    case GO_CLEAROBJ:
                        clear_command(command);
                        break;
                    case GO_TOP:
                        break;
                    default:
                        bug("ACTION_RETURNED_PHASE_CODE_BEYOND_END_OF_SWITCH");
                    }
                } /* while command has not been fully processed */
            } /* while command is not yet given */
        } /* while command is not executed */

        /* command completely executed; we return true. */
        return true;
    }


    /*
     * Actions for the duneon-running code.
     *
     * Copyright (c) 1977, 2005 by Will Crowther and Don Woods
     * Copyright (c) 2017 by Eric S. Raymond
     * SPDX-License-Identifier: BSD-2-clause
     */



    async function attack(command)
    /*  Attack.  Assume target if unambiguous.  "Throw" also links here.
     *  Attackable objects fall into two categories: enemies (snake,
     *  dwarf, etc.)  and others (bird, clam, machine).  Ambiguous if 2
     *  enemies, or no enemies but 2 others. */
    {
        let verb = command.verb;
        let obj = command.obj;

        if (obj == INTRANSITIVE) {
            let changes = 0;
            if (atdwrf(game.loc) > 0) {
                obj = DWARF;
                ++changes;
            }
            if (here(SNAKE)) {
                obj = SNAKE;
                ++changes;
            }
            if (at(DRAGON) && game.prop[DRAGON] == DRAGON_BARS) {
                obj = DRAGON;
                ++changes;
            }
            if (at(TROLL)) {
                obj = TROLL;
                ++changes;
            }
            if (at(OGRE)) {
                obj = OGRE;
                ++changes;
            }
            if (here(BEAR) && game.prop[BEAR] == UNTAMED_BEAR) {
                obj = BEAR;
                ++changes;
            }
            /* check for low-priority targets */
            if (obj == INTRANSITIVE) {
                /* Can't attack bird or machine by throwing axe. */
                if (here(BIRD) && verb != THROW) {
                    obj = BIRD;
                    ++changes;
                }
                if (here(VEND) && verb != THROW) {
                    obj = VEND;
                    ++changes;
                }
                /* Clam and oyster both treated as clam for intransitive case;
                 * no harm done. */
                if (here(CLAM) || here(OYSTER)) {
                    obj = CLAM;
                    ++changes;
                }
            }
            if (changes >= 2)
                return GO_UNKNOWN;
        }

        if (obj == BIRD) {
            if (game.closed) {
                rspeak(UNHAPPY_BIRD);
            } else {
                destroy(BIRD);
                rspeak(BIRD_DEAD);
            }
            return GO_CLEAROBJ;
        }
        if (obj == VEND) {
            state_change(VEND,
                         game.prop[VEND] == VEND_BLOCKS ? VEND_UNBLOCKS : VEND_BLOCKS);

            return GO_CLEAROBJ;
        }

        if (obj == BEAR) {
            switch (game.prop[BEAR]) {
            case UNTAMED_BEAR:
                rspeak(BEAR_HANDS);
                break;
            case SITTING_BEAR:
                rspeak(BEAR_CONFUSED);
                break;
            case CONTENTED_BEAR:
                rspeak(BEAR_CONFUSED);
                break;
            case BEAR_DEAD:
                rspeak(ALREADY_DEAD);
                break;
            }
            return GO_CLEAROBJ;
        }
        if (obj == DRAGON && game.prop[DRAGON] == DRAGON_BARS) {
            /*  Fun stuff for dragon.  If he insists on attacking it, win!
             *  Set game.prop to dead, move dragon to central loc (still
             *  fixed), move rug there (not fixed), and move him there,
             *  too.  Then do a null motion to get new description. */
            rspeak(BARE_HANDS_QUERY);
            if (!(await silent_yes())) {
                speak(arbitrary_messages[NASTY_DRAGON]);
                return GO_MOVE;
            }
            state_change(DRAGON, DRAGON_DEAD);
            game.prop[RUG] = RUG_FLOOR;
            /* Hardcoding LOC_SECRET5 as the dragon's death location is ugly.
             * The way it was computed before was worse; it depended on the
             * two dragon locations being LOC_SECRET4 and LOC_SECRET6 and
             * LOC_SECRET5 being right between them.
             */
            move(DRAGON + NOBJECTS, IS_FIXED);
            move(RUG + NOBJECTS, IS_FREE);
            move(DRAGON, LOC_SECRET5);
            move(RUG, LOC_SECRET5);
            drop(BLOOD, LOC_SECRET5);
            for (let i = 1; i <= NOBJECTS; i++) {
                if (game.place[i] == objects[DRAGON].plac ||
                    game.place[i] == objects[DRAGON].fixd)
                    move(i, LOC_SECRET5);
            }
            game.loc = LOC_SECRET5;
            return GO_MOVE;
        }

        if (obj == OGRE) {
            rspeak(OGRE_DODGE);
            if (atdwrf(game.loc) == 0)
                return GO_CLEAROBJ;

            rspeak(KNIFE_THROWN);
            destroy(OGRE);
            let dwarves = 0;
            for (let i = 1; i < PIRATE; i++) {
                if (game.dloc[i] == game.loc) {
                    ++dwarves;
                    game.dloc[i] = LOC_LONGWEST;
                    game.dseen[i] = false;
                }
            }
            rspeak((dwarves > 1) ?
                   OGRE_PANIC1 :
                   OGRE_PANIC2);
            return GO_CLEAROBJ;
        }

        switch (obj) {
        case INTRANSITIVE:
            rspeak(NO_TARGET);
            break;
        case CLAM:
        case OYSTER:
            rspeak(SHELL_IMPERVIOUS);
            break;
        case SNAKE:
            rspeak(SNAKE_WARNING);
            break;
        case DWARF:
            if (game.closed) {
                return GO_DWARFWAKE;
            }
            rspeak(BARE_HANDS_QUERY);
            break;
        case DRAGON:
            rspeak(ALREADY_DEAD);
            break;
        case TROLL:
            rspeak(ROCKY_TROLL);
            break;
        default:
            speak(actions[verb].message);
        }
        return GO_CLEAROBJ;
    }

    function bigwords(id)
    /*  FEE FIE FOE FOO (AND FUM).  Advance to next state if given in proper order.
     *  Look up foo in special section of vocab to determine which word we've got.
     *  Last word zips the eggs back to the giant room (unless already there). */
    {
        if ((game.foobar == WORD_EMPTY && id == FEE) ||
            (game.foobar == FEE && id == FIE) ||
            (game.foobar == FIE && id == FOE) ||
            (game.foobar == FOE && id == FOO) ||
            (game.foobar == FOE && id == FUM)) {
            game.foobar = id;
            if ((id != FOO) && (id != FUM)) {
                rspeak(OK_MAN);
                return GO_CLEAROBJ;
            }
            game.foobar = WORD_EMPTY;
            if (game.place[EGGS] == objects[EGGS].plac ||
                (toting(EGGS) && game.loc == objects[EGGS].plac)) {
                rspeak(NOTHING_HAPPENS);
                return GO_CLEAROBJ;
            } else {
                /*  Bring back troll if we steal the eggs back from him before
                 *  crossing. */
                if (game.place[EGGS] == LOC_NOWHERE && game.place[TROLL] == LOC_NOWHERE && game.prop[TROLL] == TROLL_UNPAID)
                    game.prop[TROLL] = TROLL_PAIDONCE;
                if (here(EGGS))
                    pspeak(EGGS, look, true, EGGS_VANISHED);
                else if (game.loc == objects[EGGS].plac)
                    pspeak(EGGS, look, true, EGGS_HERE);
                else
                    pspeak(EGGS, look, true, EGGS_DONE);
                move(EGGS, objects[EGGS].plac);

                return GO_CLEAROBJ;
            }
        } else {
            if (game.loc == LOC_GIANTROOM) {
                rspeak(START_OVER);
            } else {
                /* This is new begavior in Open Adventure - sounds better when
                 * player isn't in the Giant Room. */
                rspeak(WELL_POINTLESS);
            }
            game.foobar = WORD_EMPTY;
            return GO_CLEAROBJ;
        }
    }

    function blast()
    /*  Blast.  No effect unless you've got dynamite, which is a neat trick! */
    {
        if (game.prop[ROD2] == STATE_NOTFOUND ||
            !game.closed)
            rspeak(REQUIRES_DYNAMITE);
        else {
            if (here(ROD2)) {
                game.bonus = splatter;
                rspeak(SPLATTER_MESSAGE);
            } else if (game.loc == LOC_NE) {
                game.bonus = defeat;
                rspeak(DEFEAT_MESSAGE);
            } else {
                game.bonus = victory;
                rspeak(VICTORY_MESSAGE);
            }
            terminate(endgame);
        }
    }

    function vbreak(verb, obj)
    /*  Break.  Only works for mirror in repository and, of course, the vase. */
    {
        switch (obj) {
        case MIRROR:
            if (game.closed) {
                state_change(MIRROR, MIRROR_BROKEN);
                return GO_DWARFWAKE;
            } else {
                rspeak(TOO_FAR);
                break;
            }
        case VASE:
            if (game.prop[VASE] == VASE_WHOLE) {
                if (toting(VASE))
                    drop(VASE, game.loc);
                state_change(VASE, VASE_BROKEN);
                game.fixed[VASE] = IS_FIXED;
                break;
            }
        /* FALLTHRU */
        default:
            speak(actions[verb].message);
        }
        return (GO_CLEAROBJ);
    }

    function brief()
    /*  Brief.  Intransitive only.  Suppress full descriptions after first time. */
    {
        game.abbnum = 10000;
        game.detail = 3;
        rspeak(BRIEF_CONFIRM);
        return GO_CLEAROBJ;
    }

    function vcarry(verb, obj)
    /*  Carry an object.  Special cases for bird and cage (if bird in cage, can't
     *  take one without the other).  Liquids also special, since they depend on
     *  status of bottle.  Also various side effects, etc. */
    {
        if (obj == INTRANSITIVE) {
            /*  Carry, no object given yet.  OK if only one object present. */
            if (game.atloc[game.loc] == NO_OBJECT ||
                game.link[game.atloc[game.loc]] != 0 ||
                atdwrf(game.loc) > 0)
                return GO_UNKNOWN;
            obj = game.atloc[game.loc];
        }

        if (toting(obj)) {
            speak(actions[verb].message);
            return GO_CLEAROBJ;
        }

        if (obj == MESSAG) {
            rspeak(REMOVE_MESSAGE);
            destroy(MESSAG);
            return GO_CLEAROBJ;
        }

        if (game.fixed[obj] != IS_FREE) {
            switch (obj) {
            case PLANT:
                /* Next guard tests whether plant is tiny or stashed */
                rspeak(game.prop[PLANT] <= PLANT_THIRSTY ? DEEP_ROOTS : YOU_JOKING);
                break;
            case BEAR:
                rspeak( game.prop[BEAR] == SITTING_BEAR ? BEAR_CHAINED : YOU_JOKING);
                break;
            case CHAIN:
                rspeak( game.prop[BEAR] != UNTAMED_BEAR ? STILL_LOCKED : YOU_JOKING);
                break;
            case RUG:
                rspeak(game.prop[RUG] == RUG_HOVER ? RUG_HOVERS : YOU_JOKING);
                break;
            case URN:
                rspeak(URN_NOBUDGE);
                break;
            case CAVITY:
                rspeak(DOUGHNUT_HOLES);
                break;
            case BLOOD:
                rspeak(FEW_DROPS);
                break;
            case SIGN:
                rspeak(HAND_PASSTHROUGH);
                break;
            default:
                rspeak(YOU_JOKING);
            }
            return GO_CLEAROBJ;
        }

        if (obj == WATER ||
            obj == OIL) {
            if (!here(BOTTLE) ||
                liquid() != obj) {
                if (!toting(BOTTLE)) {
                    rspeak(NO_CONTAINER);
                    return GO_CLEAROBJ;
                }
                if (game.prop[BOTTLE] == EMPTY_BOTTLE) {
                    return (fill(verb, BOTTLE));
                } else
                    rspeak(BOTTLE_FULL);
                return GO_CLEAROBJ;
            }
            obj = BOTTLE;
        }

        if (game.holdng >= INVLIMIT) {
            rspeak(CARRY_LIMIT);
            return GO_CLEAROBJ;

        }

        if (obj == BIRD && game.prop[BIRD] != BIRD_CAGED && stashed(BIRD) != BIRD_CAGED) {
            if (game.prop[BIRD] == BIRD_FOREST_UNCAGED) {
                destroy(BIRD);
                rspeak(BIRD_CRAP);
                return GO_CLEAROBJ;
            }
            if (!toting(CAGE)) {
                rspeak(CANNOT_CARRY);
                return GO_CLEAROBJ;
            }
            if (toting(ROD)) {
                rspeak(BIRD_EVADES);
                return GO_CLEAROBJ;
            }
            game.prop[BIRD] = BIRD_CAGED;
        }
        if ((obj == BIRD ||
             obj == CAGE) &&
            (game.prop[BIRD] == BIRD_CAGED || stashed(BIRD) == BIRD_CAGED)) {
            /* expression maps BIRD to CAGE and CAGE to BIRD */
            carry(BIRD + CAGE - obj, game.loc);
        }

        carry(obj, game.loc);

        if (obj == BOTTLE && liquid() != NO_OBJECT)
            game.place[liquid()] = CARRIED;

        if (gstone(obj) && game.prop[obj] != STATE_FOUND) {
            game.prop[obj] = STATE_FOUND;
            game.prop[CAVITY] = CAVITY_EMPTY;
        }
        rspeak(OK_MAN);
        return GO_CLEAROBJ;
    }

    function chain(verb)
    /* Do something to the bear's chain */
    {
        if (verb != LOCK) {
            if (game.prop[BEAR] == UNTAMED_BEAR) {
                rspeak(BEAR_BLOCKS);
                return GO_CLEAROBJ;
            }
            if (game.prop[CHAIN] == CHAIN_HEAP) {
                rspeak(ALREADY_UNLOCKED);
                return GO_CLEAROBJ;
            }
            game.prop[CHAIN] = CHAIN_HEAP;
            game.fixed[CHAIN] = IS_FREE;
            if (game.prop[BEAR] != BEAR_DEAD)
                game.prop[BEAR] = CONTENTED_BEAR;

            switch (game.prop[BEAR]) {
            // LCOV_EXCL_START
            case BEAR_DEAD:
                /* Can't be reached until the bear can die in some way other
                 * than a bridge collapse. Leave in in case this changes, but
                 * exclude from coverage testing. */
                game.fixed[BEAR] = IS_FIXED;
                break;
            // LCOV_EXCL_STOP
            default:
                game.fixed[BEAR] = IS_FREE;
            }
            rspeak(CHAIN_UNLOCKED);
            return GO_CLEAROBJ;
        }

        if (game.prop[CHAIN] != CHAIN_HEAP) {
            rspeak(ALREADY_LOCKED);
            return GO_CLEAROBJ;
        }
        if (game.loc != objects[CHAIN].plac) {
            rspeak(NO_LOCKSITE);
            return GO_CLEAROBJ;
        }

        game.prop[CHAIN] = CHAIN_FIXED;

        if (toting(CHAIN))
            drop(CHAIN, game.loc);
        game.fixed[CHAIN] = IS_FIXED;

        rspeak(CHAIN_LOCKED);
        return GO_CLEAROBJ;
    }

    function discard(verb, obj)
    /*  Discard object.  "Throw" also comes here for most objects.  Special cases for
     *  bird (might attack snake or dragon) and cage (might contain bird) and vase.
     *  Drop coins at vending machine for extra batteries. */
    {
        if (obj == ROD && !toting(ROD) && toting(ROD2)) {
            obj = ROD2;
        }

        if (!toting(obj)) {
            speak(actions[verb].message);
            return GO_CLEAROBJ;
        }

        if (gstone(obj) && at(CAVITY) && game.prop[CAVITY] != CAVITY_FULL) {
            rspeak(GEM_FITS);
            game.prop[obj] = STATE_IN_CAVITY;
            game.prop[CAVITY] = CAVITY_FULL;
            if (here(RUG) && ((obj == EMERALD && game.prop[RUG] != RUG_HOVER) ||
                              (obj == RUBY && game.prop[RUG] == RUG_HOVER))) {
                if (obj == RUBY)
                    rspeak(RUG_SETTLES);
                else if (toting(RUG))
                    rspeak(RUG_WIGGLES);
                else
                    rspeak(RUG_RISES);
                if (!toting(RUG) || obj == RUBY) {
                    let k = (game.prop[RUG] == RUG_HOVER) ? RUG_FLOOR : RUG_HOVER;
                    game.prop[RUG] = k;
                    if (k == RUG_HOVER)
                        k = objects[SAPPH].plac;
                    move(RUG + NOBJECTS, k);
                }
            }
            drop(obj, game.loc);
            return GO_CLEAROBJ;
        }

        if (obj == COINS && here(VEND)) {
            destroy(COINS);
            drop(BATTERY, game.loc);
            pspeak(BATTERY, look, true, FRESH_BATTERIES);
            return GO_CLEAROBJ;
        }

        if (liquid() == obj)
            obj = BOTTLE;
        if (obj == BOTTLE && liquid() != NO_OBJECT) {
            game.place[liquid()] = LOC_NOWHERE;
        }

        if (obj == BEAR && at(TROLL)) {
            state_change(TROLL, TROLL_GONE);
            move(TROLL, LOC_NOWHERE);
            move(TROLL + NOBJECTS, IS_FREE);
            move(TROLL2, objects[TROLL].plac);
            move(TROLL2 + NOBJECTS, objects[TROLL].fixd);
            juggle(CHASM);
            drop(obj, game.loc);
            return GO_CLEAROBJ;
        }

        if (obj == VASE) {
            if (game.loc != objects[PILLOW].plac) {
                state_change(VASE, at(PILLOW)
                             ? VASE_WHOLE
                             : VASE_DROPPED);
                if (game.prop[VASE] != VASE_WHOLE)
                    game.fixed[VASE] = IS_FIXED;
                drop(obj, game.loc);
                return GO_CLEAROBJ;
            }
        }

        if (obj == CAGE && game.prop[BIRD] == BIRD_CAGED) {
            drop(BIRD, game.loc);
        }

        if (obj == BIRD) {
            if (at(DRAGON) && game.prop[DRAGON] == DRAGON_BARS) {
                rspeak(BIRD_BURNT);
                destroy(BIRD);
                return GO_CLEAROBJ;
            }
            if (here(SNAKE)) {
                rspeak(BIRD_ATTACKS);
                if (game.closed)
                    return GO_DWARFWAKE;
                destroy(SNAKE);
                /* Set game.prop for use by travel options */
                game.prop[SNAKE] = SNAKE_CHASED;
            } else
                rspeak(OK_MAN);

            game.prop[BIRD] = forest(game.loc) ? BIRD_FOREST_UNCAGED : BIRD_UNCAGED;
            drop(obj, game.loc);
            return GO_CLEAROBJ;
        }

        rspeak(OK_MAN);
        drop(obj, game.loc);
        return GO_CLEAROBJ;
    }

    function drink(verb, obj)
    /*  Drink.  If no object, assume water and look for it here.  If water is in
     *  the bottle, drink that, else must be at a water loc, so drink stream. */
    {
        if (obj == INTRANSITIVE && liqloc(game.loc) != WATER &&
            (liquid() != WATER || !here(BOTTLE))) {
            return GO_UNKNOWN;
        }

        if (obj == BLOOD) {
            destroy(BLOOD);
            state_change(DRAGON, DRAGON_BLOODLESS);
            game.blooded = true;
            return GO_CLEAROBJ;
        }

        if (obj != INTRANSITIVE && obj != WATER) {
            rspeak(RIDICULOUS_ATTEMPT);
            return GO_CLEAROBJ;
        }
        if (liquid() == WATER && here(BOTTLE)) {
            game.place[WATER] = LOC_NOWHERE;
            state_change(BOTTLE, EMPTY_BOTTLE);
            return GO_CLEAROBJ;
        }

        speak(actions[verb].message);
        return GO_CLEAROBJ;
    }

    function eat(verb, obj)
    /*  Eat.  Intransitive: assume food if present, else ask what.  Transitive: food
     *  ok, some things lose appetite, rest are ridiculous. */
    {
        switch (obj) {
        case INTRANSITIVE:
            if (!here(FOOD))
                return GO_UNKNOWN;
        /* FALLTHRU */
        case FOOD:
            destroy(FOOD);
            rspeak(THANKS_DELICIOUS);
            break;
        case BIRD:
        case SNAKE:
        case CLAM:
        case OYSTER:
        case DWARF:
        case DRAGON:
        case TROLL:
        case BEAR:
        case OGRE:
            rspeak(LOST_APPETITE);
            break;
        default:
            speak(actions[verb].message);
        }
        return GO_CLEAROBJ;
    }

    function extinguish(verb, obj)
    /* Extinguish.  Lamp, urn, dragon/volcano (nice try). */
    {
        if (obj == INTRANSITIVE) {
            if (here(LAMP) && game.prop[LAMP] == LAMP_BRIGHT)
                obj = LAMP;
            if (here(URN) && game.prop[URN] == URN_LIT)
                obj = URN;
            if (obj == INTRANSITIVE)
                return GO_UNKNOWN;
        }

        switch (obj) {
        case URN:
            if (game.prop[URN] != URN_EMPTY) {
                state_change(URN, URN_DARK);
            } else {
                pspeak(URN, change, true, URN_DARK);
            }
            break;
        case LAMP:
            state_change(LAMP, LAMP_DARK);
            rspeak(dark(game.loc) ?
                   PITCH_DARK :
                   NO_MESSAGE);
            break;
        case DRAGON:
        case VOLCANO:
            rspeak(BEYOND_POWER);
            break;
        default:
            speak(actions[verb].message);
        }
        return GO_CLEAROBJ;
    }

    function feed(verb, obj)
    /*  Feed.  If bird, no seed.  Snake, dragon, troll: quip.  If dwarf, make him
     *  mad.  Bear, special. */
    {
        switch (obj) {
        case BIRD:
            rspeak(BIRD_PINING);
            break;
        case DRAGON:
            if (game.prop[DRAGON] != DRAGON_BARS)
                rspeak(RIDICULOUS_ATTEMPT);
            else
                rspeak(NOTHING_EDIBLE);
            break;
        case SNAKE:
            if (!game.closed && here(BIRD)) {
                destroy(BIRD);
                rspeak(BIRD_DEVOURED);
            } else
                rspeak(NOTHING_EDIBLE);
            break;
        case TROLL:
            rspeak(TROLL_VICES);
            break;
        case DWARF:
            if (here(FOOD)) {
                game.dflag += 2;
                rspeak(REALLY_MAD);
            } else
                speak(actions[verb].message);
            break;
        case BEAR:
            if (game.prop[BEAR] == BEAR_DEAD) {
                rspeak(RIDICULOUS_ATTEMPT);
                break;
            }
            if (game.prop[BEAR] == UNTAMED_BEAR) {
                if (here(FOOD)) {
                    destroy(FOOD);
                    game.fixed[AXE] = IS_FREE;
                    game.prop[AXE] = AXE_HERE;
                    state_change(BEAR, SITTING_BEAR);
                } else
                    rspeak(NOTHING_EDIBLE);
                break;
            }
            speak(actions[verb].message);
            break;
        case OGRE:
            if (here(FOOD))
                rspeak(OGRE_FULL);
            else
                speak(actions[verb].message);
            break;
        default:
            rspeak(AM_GAME);
        }
        return GO_CLEAROBJ;
    }

    function fill(verb, obj)
    /*  Fill.  Bottle or urn must be empty, and liquid available.  (Vase
     *  is nasty.) */
    {
        if (obj == VASE) {
            if (liqloc(game.loc) == NO_OBJECT) {
                rspeak(FILL_INVALID);
                return GO_CLEAROBJ;
            }
            if (!toting(VASE)) {
                rspeak(ARENT_CARRYING);
                return GO_CLEAROBJ;
            }
            rspeak(SHATTER_VASE);
            game.prop[VASE] = VASE_BROKEN;
            game.fixed[VASE] = IS_FIXED;
            drop(VASE, game.loc);
            return GO_CLEAROBJ;
        }

        if (obj == URN) {
            if (game.prop[URN] != URN_EMPTY) {
                rspeak(FULL_URN);
                return GO_CLEAROBJ;
            }
            if (!here(BOTTLE)) {
                rspeak(FILL_INVALID);
                return GO_CLEAROBJ;
            }
            let k = liquid();
            switch (k) {
            case WATER:
                game.prop[BOTTLE] = EMPTY_BOTTLE;
                rspeak(WATER_URN);
                break;
            case OIL:
                game.prop[URN] = URN_DARK;
                game.prop[BOTTLE] = EMPTY_BOTTLE;
                rspeak(OIL_URN);
                break;
            case NO_OBJECT:
            default:
                rspeak(FILL_INVALID);
                return GO_CLEAROBJ;
            }
            game.place[k] = LOC_NOWHERE;
            return GO_CLEAROBJ;
        }
        if (obj != INTRANSITIVE && obj != BOTTLE) {
            speak(actions[verb].message);
            return GO_CLEAROBJ;
        }
        if (obj == INTRANSITIVE && !here(BOTTLE))
            return GO_UNKNOWN;

        if (here(URN) && game.prop[URN] != URN_EMPTY) {
            rspeak(URN_NOPOUR);
            return GO_CLEAROBJ;
        }
        if (liquid() != NO_OBJECT) {
            rspeak(BOTTLE_FULL);
            return GO_CLEAROBJ;
        }
        if (liqloc(game.loc) == NO_OBJECT) {
            rspeak(NO_LIQUID);
            return GO_CLEAROBJ;
        }

        state_change(BOTTLE, (liqloc(game.loc) == OIL)
                     ? OIL_BOTTLE
                     : WATER_BOTTLE);
        if (toting(BOTTLE))
            game.place[liquid()] = CARRIED;
        return GO_CLEAROBJ;
    }

    function find(verb, obj)
    /* Find.  Might be carrying it, or it might be here.  Else give caveat. */
    {
        if (toting(obj)) {
            rspeak(ALREADY_CARRYING);
            return GO_CLEAROBJ;
        }

        if (game.closed) {
            rspeak(NEEDED_NEARBY);
            return GO_CLEAROBJ;
        }

        if (at(obj) ||
            (liquid() == obj && at(BOTTLE)) ||
            obj == liqloc(game.loc) ||
            (obj == DWARF && atdwrf(game.loc) > 0)) {
            rspeak(YOU_HAVEIT);
            return GO_CLEAROBJ;
        }


        speak(actions[verb].message);
        return GO_CLEAROBJ;
    }

    function fly(verb, obj)
    /* Fly.  Snide remarks unless hovering rug is here. */
    {
        if (obj == INTRANSITIVE) {
            if (!here(RUG)) {
                rspeak(FLAP_ARMS);
                return GO_CLEAROBJ;
            }
            if (game.prop[RUG] != RUG_HOVER) {
                rspeak(RUG_NOTHING2);
                return GO_CLEAROBJ;
            }
            obj = RUG;
        }

        if (obj != RUG) {
            speak(actions[verb].message);
            return GO_CLEAROBJ;
        }
        if (game.prop[RUG] != RUG_HOVER) {
            rspeak(RUG_NOTHING1);
            return GO_CLEAROBJ;
        }
        game.oldlc2 = game.oldloc;
        game.oldloc = game.loc;

        if (game.prop[SAPPH] == STATE_NOTFOUND) {
            game.newloc = game.place[SAPPH];
            rspeak(RUG_GOES);
        } else {
            game.newloc = LOC_CLIFF;
            rspeak(RUG_RETURNS);
        }
        return GO_TERMINATE;
    }

    function inven()
    /* Inventory. If object, treat same as find.  Else report on current burden. */
    {
        let empty = true;
        for (let i = 1; i <= NOBJECTS; i++) {
            if (i == BEAR ||
                !toting(i))
                continue;
            if (empty) {
                rspeak(NOW_HOLDING);
                empty = false;
            }
            pspeak(i, touch, false, -1);
        }
        if (toting(BEAR))
            rspeak(TAME_BEAR);
        if (empty)
            rspeak(NO_CARRY);
        return GO_CLEAROBJ;
    }

    function light(verb, obj)
    /*  Light.  Applicable only to lamp and urn. */
    {
        if (obj == INTRANSITIVE) {
            let selects = 0;
            if (here(LAMP) && game.prop[LAMP] == LAMP_DARK && game.limit >= 0) {
                obj = LAMP;
                selects++;
            }
            if (here(URN) && game.prop[URN] == URN_DARK) {
                obj =  URN;
                selects++;
            }
            if (selects != 1)
                return GO_UNKNOWN;
        }

        switch (obj) {
        case URN:
            state_change(URN, game.prop[URN] == URN_EMPTY ?
                         URN_EMPTY :
                         URN_LIT);
            break;
        case LAMP:
            if (game.limit < 0) {
                rspeak(LAMP_OUT);
                break;
            }
            state_change(LAMP, LAMP_BRIGHT);
            if (game.wzdark)
                return GO_TOP;
            break;
        default:
            speak(actions[verb].message);
        }
        return GO_CLEAROBJ;
    }

    function listen()
    /*  Listen.  Intransitive only.  Print stuff based on object sound proprties. */
    {
        let sound = locations[game.loc].sound;
        if (sound != SILENT) {
            rspeak(sound);
            if (!locations[game.loc].loud)
                rspeak(NO_MESSAGE);
            return GO_CLEAROBJ;
        }
        for (let i = 1; i <= NOBJECTS; i++) {
            if (!here(i) ||
                objects[i].sounds[0] == null ||
                game.prop[i] < 0)
                continue;
            let mi =  game.prop[i];
            /* (ESR) Some unpleasant magic on object states here. Ideally
             * we'd have liked the bird to be a normal object that we can
             * use state_change() on; can't do it, because there are
             * actually two different series of per-state birdsounds
             * depending on whether player has drunk dragon's blood. */
            if (i == BIRD)
                mi += 3 * game.blooded;
            pspeak(i, hear, true, mi, game.zzword);
            rspeak(NO_MESSAGE);
            if (i == BIRD && mi == BIRD_ENDSTATE)
                destroy(BIRD);
            return GO_CLEAROBJ;
        }
        rspeak(ALL_SILENT);
        return GO_CLEAROBJ;
    }

    function lock(verb, obj)
    /* Lock, unlock, no object given.  Assume various things if present. */
    {
        if (obj == INTRANSITIVE) {
            if (here(CLAM))
                obj = CLAM;
            if (here(OYSTER))
                obj = OYSTER;
            if (at(DOOR))
                obj = DOOR;
            if (at(GRATE))
                obj = GRATE;
            if (here(CHAIN))
                obj = CHAIN;
            if (obj == INTRANSITIVE) {
                rspeak(NOTHING_LOCKED);
                return GO_CLEAROBJ;
            }
        }

        /*  Lock, unlock object.  Special stuff for opening clam/oyster
         *  and for chain. */

        switch (obj) {
        case CHAIN:
            if (here(KEYS)) {
                return chain(verb);
            } else
                rspeak(NO_KEYS);
            break;
        case GRATE:
            if (here(KEYS)) {
                if (game.closng) {
                    rspeak(EXIT_CLOSED);
                    if (!game.panic)
                        game.clock2 = PANICTIME;
                    game.panic = true;
                } else {
                    state_change(GRATE, (verb == LOCK) ?
                                 GRATE_CLOSED :
                                 GRATE_OPEN);
                }
            } else
                rspeak(NO_KEYS);
            break;
        case CLAM:
            if (verb == LOCK)
                rspeak(HUH_MAN);
            else if (!toting(TRIDENT))
                rspeak(CLAM_OPENER);
            else {
                destroy(CLAM);
                drop(OYSTER, game.loc);
                drop(PEARL, LOC_CULDESAC);
                rspeak(PEARL_FALLS);
            }
            break;
        case OYSTER:
            if (verb == LOCK)
                rspeak(HUH_MAN);
            else if (toting(OYSTER))
                rspeak(DROP_OYSTER);
            else if (!toting(TRIDENT))
                rspeak(OYSTER_OPENER);
            else
                rspeak(OYSTER_OPENS);
            break;
        case DOOR:
            rspeak((game.prop[DOOR] == DOOR_UNRUSTED) ? OK_MAN : RUSTY_DOOR);
            break;
        case CAGE:
            rspeak( NO_LOCK);
            break;
        case KEYS:
            rspeak(CANNOT_UNLOCK);
            break;
        default:
            speak(actions[verb].message);
        }

        return GO_CLEAROBJ;
    }

    function pour(verb, obj)
    /*  Pour.  If no object, or object is bottle, assume contents of bottle.
     *  special tests for pouring water or oil on plant or rusty door. */
    {
        if (obj == BOTTLE ||
            obj == INTRANSITIVE)
            obj = liquid();
        if (obj == NO_OBJECT)
            return GO_UNKNOWN;
        if (!toting(obj)) {
            speak(actions[verb].message);
            return GO_CLEAROBJ;
        }

        if (obj != OIL && obj != WATER) {
            rspeak(CANT_POUR);
            return GO_CLEAROBJ;
        }
        if (here(URN) && game.prop[URN] == URN_EMPTY)
            return fill(verb, URN);
        game.prop[BOTTLE] = EMPTY_BOTTLE;
        game.place[obj] = LOC_NOWHERE;
        if (!(at(PLANT) ||
              at(DOOR))) {
            rspeak(GROUND_WET);
            return GO_CLEAROBJ;
        }
        if (!at(DOOR)) {
            if (obj == WATER) {
                /* cycle through the three plant states */
                state_change(PLANT, mod(game.prop[PLANT] + 1, 3));
                game.prop[PLANT2] = game.prop[PLANT];
                return GO_MOVE;
            } else {
                rspeak(SHAKING_LEAVES);
                return GO_CLEAROBJ;
            }
        } else {
            state_change(DOOR, (obj == OIL) ?
                         DOOR_UNRUSTED :
                         DOOR_RUSTED);
            return GO_CLEAROBJ;
        }
    }

    async function quit()
    /*  Quit.  Intransitive only.  Verify intent and exit if that's what he wants. */
    {
        if (await yes(arbitrary_messages[REALLY_QUIT], arbitrary_messages[OK_MAN], arbitrary_messages[OK_MAN]))
            terminate(quitgame);
        return GO_CLEAROBJ;
    }

    async function read(command)
    /*  Read.  Print stuff based on objtxt.  Oyster (?) is special case. */
    {
        if (command.obj == INTRANSITIVE) {
            command.obj = NO_OBJECT;
            for (let i = 1; i <= NOBJECTS; i++) {
                if (here(i) && objects[i].texts[0] != null && game.prop[i] >= 0)
                    command.obj = command.obj * NOBJECTS + i;
            }
            if (command.obj > NOBJECTS ||
                command.obj == NO_OBJECT ||
                dark(game.loc))
                return GO_UNKNOWN;
        }

        if (dark(game.loc)) {
            sspeak(NO_SEE, command.word[0].raw);
        } else if (command.obj == OYSTER && !game.clshnt && game.closed) {
            game.clshnt = await yes(arbitrary_messages[CLUE_QUERY], arbitrary_messages[WAYOUT_CLUE], arbitrary_messages[OK_MAN]);
        } else if (objects[command.obj].texts[0] == null ||
                   game.prop[command.obj] == STATE_NOTFOUND) {
            speak(actions[command.verb].message);
        } else
            pspeak(command.obj, study, true, game.prop[command.obj]);
        return GO_CLEAROBJ;
    }

    function reservoir()
    /*  Z'ZZZ (word gets recomputed at startup; different each game). */
    {
        if (!at(RESER) && game.loc != LOC_RESBOTTOM) {
            rspeak(NOTHING_HAPPENS);
            return GO_CLEAROBJ;
        } else {
            state_change(RESER,
                         game.prop[RESER] == WATERS_PARTED ? WATERS_UNPARTED : WATERS_PARTED);
            if (at(RESER))
                return GO_CLEAROBJ;
            else {
                game.oldlc2 = game.loc;
                game.newloc = LOC_NOWHERE;
                rspeak(NOT_BRIGHT);
                return GO_TERMINATE;
            }
        }
    }

    function rub(verb, obj)
    /* Rub.  Yields various snide remarks except for lit urn. */
    {
        if (obj == URN && game.prop[URN] == URN_LIT) {
            destroy(URN);
            drop(AMBER, game.loc);
            game.prop[AMBER] = AMBER_IN_ROCK;
            --game.tally;
            drop(CAVITY, game.loc);
            rspeak(URN_GENIES);
        } else if (obj != LAMP) {
            rspeak(PECULIAR_NOTHING);
        } else {
            speak(actions[verb].message);
        }
        return GO_CLEAROBJ;
    }

    function say(command)
    /* Say.  Echo WD2. Magic words override. */
    {
        if (command.word[1].type == MOTION &&
            (command.word[1].id == XYZZY ||
             command.word[1].id == PLUGH ||
             command.word[1].id == PLOVER)) {
            return GO_WORD2;
        }
        if (command.word[1].type == ACTION && command.word[1].id == PART)
            return reservoir();

        if (command.word[1].type == ACTION &&
            (command.word[1].id == FEE ||
             command.word[1].id == FIE ||
             command.word[1].id == FOE ||
             command.word[1].id == FOO ||
             command.word[1].id == FUM ||
             command.word[1].id == PART)) {
            return bigwords(command.word[1].id);
        }
        sspeak(OKEY_DOKEY, command.word[1].raw);
        return GO_CLEAROBJ;
    }

    function throw_support(spk)
    {
        rspeak(spk);
        drop(AXE, game.loc);
        return GO_MOVE;
    }

    function vthrow(command)
    /*  Throw.  Same as discard unless axe.  Then same as attack except
     *  ignore bird, and if dwarf is present then one might be killed.
     *  (Only way to do so!)  Axe also special for dragon, bear, and
     *  troll.  Treasures special for troll. */
    {
        if (!toting(command.obj)) {
            speak(actions[command.verb].message);
            return GO_CLEAROBJ;
        }
        if (objects[command.obj].is_treasure && at(TROLL)) {
            /*  Snarf a treasure for the troll. */
            drop(command.obj, LOC_NOWHERE);
            move(TROLL, LOC_NOWHERE);
            move(TROLL + NOBJECTS, IS_FREE);
            drop(TROLL2, objects[TROLL].plac);
            drop(TROLL2 + NOBJECTS, objects[TROLL].fixd);
            juggle(CHASM);
            rspeak(TROLL_SATISFIED);
            return GO_CLEAROBJ;
        }
        if (command.obj == FOOD && here(BEAR)) {
            /* But throwing food is another story. */
            command.obj = BEAR;
            return (feed(command.verb, command.obj));
        }
        if (command.obj != AXE)
            return (discard(command.verb, command.obj));
        else {
            if (atdwrf(game.loc) <= 0) {
                if (at(DRAGON) && game.prop[DRAGON] == DRAGON_BARS)
                    return throw_support(DRAGON_SCALES);
                if (at(TROLL))
                    return throw_support(TROLL_RETURNS);
                if (at(OGRE))
                    return throw_support(OGRE_DODGE);
                if (here(BEAR) && game.prop[BEAR] == UNTAMED_BEAR) {
                    /* This'll teach him to throw the axe at the bear! */
                    drop(AXE, game.loc);
                    game.fixed[AXE] = IS_FIXED;
                    juggle(BEAR);
                    state_change(AXE, AXE_LOST);
                    return GO_CLEAROBJ;
                }
                command.obj = INTRANSITIVE;
                return (attack(command));
            }

            if (randrange(NDWARVES + 1) < game.dflag) {
                return throw_support(DWARF_DODGES);
            } else {
                let i = atdwrf(game.loc);
                game.dseen[i] = false;
                game.dloc[i] = LOC_NOWHERE;
                return throw_support((++game.dkill == 1) ?
                                     DWARF_SMOKE :
                                     KILLED_DWARF);
            }
        }
    }

    function wake(verb, obj)
    /* Wake.  Only use is to disturb the dwarves. */
    {
        if (obj != DWARF ||
            !game.closed) {
            speak(actions[verb].message);
            return GO_CLEAROBJ;
        } else {
            rspeak(PROD_DWARF);
            return GO_DWARFWAKE;
        }
    }

    function seed(verb, arg)
    /* Set seed */
    {
        let seed = strtol(arg, null, 10);
        speak(actions[verb].message, seed);
        set_seed(seed);
        --game.turns;
        return GO_TOP;
    }

    function waste(verb, turns)
    /* Burn turns */
    {
        game.limit -= turns;
        speak(actions[verb].message, game.limit);
        return GO_TOP;
    }

    function wave(verb, obj)
    /* Wave.  No effect unless waving rod at fissure or at bird. */
    {
        if (obj != ROD ||
            !toting(obj) ||
            (!here(BIRD) &&
             (game.closng ||
              !at(FISSURE)))) {
            speak(((!toting(obj)) && (obj != ROD ||
                                      !toting(ROD2))) ?
                  arbitrary_messages[ARENT_CARRYING] :
                  actions[verb].message);
            return GO_CLEAROBJ;
        }

        if (game.prop[BIRD] == BIRD_UNCAGED && game.loc == game.place[STEPS] && game.prop[JADE] == STATE_NOTFOUND) {
            drop(JADE, game.loc);
            game.prop[JADE] = STATE_FOUND;
            --game.tally;
            rspeak(NECKLACE_FLY);
            return GO_CLEAROBJ;
        } else {
            if (game.closed) {
                rspeak((game.prop[BIRD] == BIRD_CAGED) ?
                       CAGE_FLY :
                       FREE_FLY);
                return GO_DWARFWAKE;
            }
            if (game.closng ||
                !at(FISSURE)) {
                rspeak((game.prop[BIRD] == BIRD_CAGED) ?
                       CAGE_FLY :
                       FREE_FLY);
                return GO_CLEAROBJ;
            }
            if (here(BIRD))
                rspeak((game.prop[BIRD] == BIRD_CAGED) ?
                       CAGE_FLY :
                       FREE_FLY);

            state_change(FISSURE,
                         game.prop[FISSURE] == BRIDGED ? UNBRIDGED : BRIDGED);
            return GO_CLEAROBJ;
        }
    }

    async function action(command)
    /*  Analyse a verb.  Remember what it was, go back for object if second word
     *  unless verb is "say", which snarfs arbitrary second word.
     */
    {
        // The C program receives the command by value, so changes made here must not leak out.
        command = Object.assign({}, command);
        /* Previously, actions that result in a message, but don't do anything
         * further were called "specials". Now they're handled here as normal
         * actions. If noaction is true, then we spit out the message and return */
        if (actions[command.verb].noaction) {
            speak(actions[command.verb].message);
            return GO_CLEAROBJ;
        }

        if (command.part == unknown) {
            /*  Analyse an object word.  See if the thing is here, whether
             *  we've got a verb yet, and so on.  Object must be here
             *  unless verb is "find" or "invent(ory)" (and no new verb
             *  yet to be analysed).  Water and oil are also funny, since
             *  they are never actually dropped at any location, but might
             *  be here inside the bottle or urn or as a feature of the
             *  location. */
            if (here(command.obj))
                /* FALL THROUGH */;
            else if (command.obj == DWARF && atdwrf(game.loc) > 0)
                /* FALL THROUGH */;
            else if ((liquid() == command.obj && here(BOTTLE)) ||
                     command.obj == liqloc(game.loc))
                /* FALL THROUGH */;
            else if (command.obj == OIL && here(URN) && game.prop[URN] != URN_EMPTY) {
                command.obj = URN;
                /* FALL THROUGH */;
            } else if (command.obj == PLANT && at(PLANT2) && game.prop[PLANT2] != PLANT_THIRSTY) {
                command.obj = PLANT2;
                /* FALL THROUGH */;
            } else if (command.obj == KNIFE && game.knfloc == game.loc) {
                game.knfloc = -1;
                rspeak(KNIVES_VANISH);
                return GO_CLEAROBJ;
            } else if (command.obj == ROD && here(ROD2)) {
                command.obj = ROD2;
                /* FALL THROUGH */;
            } else if ((command.verb == FIND ||
                        command.verb == INVENTORY) && (command.word[1].id == WORD_EMPTY || command.word[1].id == WORD_NOT_FOUND))
                /* FALL THROUGH */;
            else {
                sspeak(NO_SEE, command.word[0].raw);
                return GO_CLEAROBJ;
            }

            if (command.verb != 0)
                command.part = transitive;
        }

        switch (command.part) {
        case intransitive:
            if (command.word[1].raw.length > 0 && command.verb != SAY)
                return GO_WORD2;
            if (command.verb == SAY)
                /* KEYS is not special, anything not NO_OBJECT or INTRANSITIVE
                 * will do here. We're preventing interpretation as an intransitive
                 * verb when the word is unknown. */
                command.obj = command.word[1].raw.length > 0 ? KEYS : NO_OBJECT;
            if (command.obj == NO_OBJECT ||
                command.obj == INTRANSITIVE) {
                /*  Analyse an intransitive verb (ie, no object given yet). */
                switch (command.verb) {
                case CARRY:
                    return vcarry(command.verb, INTRANSITIVE);
                case  DROP:
                    return GO_UNKNOWN;
                case  SAY:
                    return GO_UNKNOWN;
                case  UNLOCK:
                    return lock(command.verb, INTRANSITIVE);
                case  NOTHING: {
                    rspeak(OK_MAN);
                    return (GO_CLEAROBJ);
                }
                case  LOCK:
                    return lock(command.verb, INTRANSITIVE);
                case  LIGHT:
                    return light(command.verb, INTRANSITIVE);
                case  EXTINGUISH:
                    return extinguish(command.verb, INTRANSITIVE);
                case  WAVE:
                    return GO_UNKNOWN;
                case  TAME:
                    return GO_UNKNOWN;
                case GO: {
                    speak(actions[command.verb].message);
                    return GO_CLEAROBJ;
                }
                case ATTACK:
                    command.obj = INTRANSITIVE;
                    return attack(command);
                case POUR:
                    return pour(command.verb, INTRANSITIVE);
                case EAT:
                    return eat(command.verb, INTRANSITIVE);
                case DRINK:
                    return drink(command.verb, INTRANSITIVE);
                case RUB:
                    return GO_UNKNOWN;
                case THROW:
                    return GO_UNKNOWN;
                case QUIT:
                    return quit();
                case FIND:
                    return GO_UNKNOWN;
                case INVENTORY:
                    return inven();
                case FEED:
                    return GO_UNKNOWN;
                case FILL:
                    return fill(command.verb, INTRANSITIVE);
                case BLAST:
                    blast();
                    return GO_CLEAROBJ;
                case SCORE:
                    score(scoregame);
                    return GO_CLEAROBJ;
                case FEE:
                case FIE:
                case FOE:
                case FOO:
                case FUM:
                    return bigwords(command.word[0].id);
                case BRIEF:
                    return brief();
                case READ:
                    command.obj = INTRANSITIVE;
                    return read(command);
                case BREAK:
                    return GO_UNKNOWN;
                case WAKE:
                    return GO_UNKNOWN;
                case SAVE:
                    return suspend();
                case RESUME:
                    return resume();
                case FLY:
                    return fly(command.verb, INTRANSITIVE);
                case LISTEN:
                    return listen();
                case PART:
                    return reservoir();
                case SEED:
                case WASTE:
                    rspeak(NUMERIC_REQUIRED);
                    return GO_TOP;
                default: // LCOV_EXCL_LINE
                    bug(INTRANSITIVE_ACTION_VERB_EXCEEDS_GOTO_LIST); // LCOV_EXCL_LINE
                }
            }
        /* FALLTHRU */
        case transitive:
            /*  Analyse a transitive verb. */
            switch (command.verb) {
            case  CARRY:
                return vcarry(command.verb, command.obj);
            case  DROP:
                return discard(command.verb, command.obj);
            case  SAY:
                return say(command);
            case  UNLOCK:
                return lock(command.verb, command.obj);
            case  NOTHING: {
                rspeak(OK_MAN);
                return (GO_CLEAROBJ);
            }
            case  LOCK:
                return lock(command.verb, command.obj);
            case LIGHT:
                return light(command.verb, command.obj);
            case EXTINGUISH:
                return extinguish(command.verb, command.obj);
            case WAVE:
                return wave(command.verb, command.obj);
            case TAME: {
                speak(actions[command.verb].message);
                return GO_CLEAROBJ;
            }
            case GO: {
                speak(actions[command.verb].message);
                return GO_CLEAROBJ;
            }
            case ATTACK:
                return attack(command);
            case POUR:
                return pour(command.verb, command.obj);
            case EAT:
                return eat(command.verb, command.obj);
            case DRINK:
                return drink(command.verb, command.obj);
            case RUB:
                return rub(command.verb, command.obj);
            case THROW:
                return vthrow(command);
            case QUIT: {
                speak(actions[command.verb].message);
                return GO_CLEAROBJ;
            }
            case FIND:
                return find(command.verb, command.obj);
            case INVENTORY:
                return find(command.verb, command.obj);
            case FEED:
                return feed(command.verb, command.obj);
            case FILL:
                return fill(command.verb, command.obj);
            case BLAST:
                blast();
                return GO_CLEAROBJ;
            case SCORE: {
                speak(actions[command.verb].message);
                return GO_CLEAROBJ;
            }
            case FEE:
            case FIE:
            case FOE:
            case FOO:
            case FUM: {
                speak(actions[command.verb].message);
                return GO_CLEAROBJ;
            }
            case BRIEF: {
                speak(actions[command.verb].message);
                return GO_CLEAROBJ;
            }
            case READ:
                return read(command);
            case BREAK:
                return vbreak(command.verb, command.obj);
            case WAKE:
                return wake(command.verb, command.obj);
            case SAVE: {
                speak(actions[command.verb].message);
                return GO_CLEAROBJ;
            }
            case RESUME: {
                speak(actions[command.verb].message);
                return GO_CLEAROBJ;
            }
            case FLY:
                return fly(command.verb, command.obj);
            case LISTEN: {
                speak(actions[command.verb].message);
                return GO_CLEAROBJ;
            }
            // LCOV_EXCL_START
            // This case should never happen - here only as placeholder
            case PART:
                return reservoir();
            // LCOV_EXCL_STOP
            case SEED:
                return seed(command.verb, command.word[1].raw);
            case WASTE:
                return waste(command.verb, parseInt(command.word[1].raw));
            default: // LCOV_EXCL_LINE
                bug(TRANSITIVE_ACTION_VERB_EXCEEDS_GOTO_LIST); // LCOV_EXCL_LINE
            }
        case unknown:
            /* Unknown verb, couldn't deduce object - might need hint */
            sspeak(WHAT_DO, command.word[0].raw);
            return GO_CHECKHINT;
        default: // LCOV_EXCL_LINE
            bug(SPEECHPART_NOT_TRANSITIVE_OR_INTRANSITIVE_OR_UNKNOWN); // LCOV_EXCL_LINE
        }
    }


    /*  Scoring and wrap-up, ported from score.c */

    let mxscor = 0;  /* ugh..the price for having score() not exit. */

    function score(mode) {
        /* mode is 'scoregame' if scoring, 'quitgame' if quitting, 'endgame' if died or won */
        let score = 0;

        /*  The present scoring algorithm is as follows:
         *     Objective:          Points:        Present total possible:
         *  Getting well into cave   25                    25
         *  Each treasure < chest    12                    60
         *  Treasure chest itself    14                    14
         *  Each treasure > chest    16                   224
         *  Surviving             (MAX-NUM)*10             30
         *  Not quitting              4                     4
         *  Reaching "game.closng"   25                    25
         *  "Closed": Quit/Killed    10
         *            Klutzed        25
         *            Wrong way      30
         *            Success        45                    45
         *  Came to Witt's End        1                     1
         *  Round out the total       2                     2
         *                                       TOTAL:   430
         *  Points can also be deducted for using hints or too many turns, or for
         *  saving intermediate positions. */

        /*  First tally up the treasures.  Must be in building and not broken.
         *  Give the poor guy 2 points just for finding each treasure. */
        mxscor = 0;
        for (let i = 1; i <= NOBJECTS; i++) {
            if (!objects[i].is_treasure)
                continue;
            if (objects[i].inventory !== null) {
                let k = 12;
                if (i == CHEST)
                    k = 14;
                if (i > CHEST)
                    k = 16;
                if (game.prop[i] > STATE_NOTFOUND)
                    score += 2;
                if (game.place[i] == LOC_BUILDING && game.prop[i] == STATE_FOUND)
                    score += k - 2;
                mxscor += k;
            }
        }

        /*  Now look at how he finished and how far he got.  NDEATHS and game.numdie tell us how
         *  well he survived.  game.dflag will tell us if he ever got suitably deep into the cave.
         *  game.closng still indicates whether he reached the endgame.  And if he got as far as
         *  "cave closed" (indicated by "game.closed"), then bonus is zero for mundane exits or
         *  133, 134, 135 if he blew it (so to speak). */
        score += (NDEATHS - game.numdie) * 10;
        mxscor += NDEATHS * 10;
        if (mode == endgame)
            score += 4;
        mxscor += 4;
        if (game.dflag != 0)
            score += 25;
        mxscor += 25;
        if (game.closng)
            score += 25;
        mxscor += 25;
        if (game.closed) {
            if (game.bonus == none)
                score += 10;
            if (game.bonus == splatter)
                score += 25;
            if (game.bonus == defeat)
                score += 30;
            if (game.bonus == victory)
                score += 45;
        }
        mxscor += 45;

        /* Did he come to Witt's End as he should? */
        if (game.place[MAGAZINE] == LOC_WITTSEND)
            score += 1;
        mxscor += 1;

        /* Round it off. */
        score += 2;
        mxscor += 2;

        /* Deduct for hints/turns/saves. Hints < 4 are special; see database desc. */
        for (let i = 0; i < NHINTS; i++) {
            if (game.hinted[i])
                score = score - hints[i].penalty;
        }
        if (game.novice)
            score -= 5;
        if (game.clshnt)
            score -= 10;
        score = score - game.trnluz - game.saved;

        /* Return to score command if that's where we came from. */
        if (mode == scoregame) {
            rspeak(GARNERED_POINTS, score, mxscor, game.turns, game.turns);
        }

        return score;
    }

    function terminate(mode) {
        /* End of game.  Let's tell him all about it. */
        const points = score(mode);

        if (points + game.trnluz + 1 >= mxscor && game.trnluz != 0)
            rspeak(TOOK_LONG);
        if (points + game.saved + 1 >= mxscor && game.saved != 0)
            rspeak(WITHOUT_SUSPENDS);
        rspeak(TOTAL_SCORE, points, mxscor, game.turns, game.turns);
        for (let i = 1; i <= NCLASSES; i++) {
            if (classes[i].threshold >= points) {
                speak(classes[i].message);
                const more = classes[i].threshold + 1 - points;
                rspeak(NEXT_HIGHER, more, more);
                throw new GameEnd("finished");
            }
        }
        rspeak(OFF_SCALE);
        rspeak(NO_HIGHER);
        throw new GameEnd("finished");
    }

    /*  Saving and resuming, ported from saveresume.c.  The C program writes a binary file; here
     *  the game state is stored as JSON through the page (io.saveState / io.loadState). */

    const SAVE_VERSION = 28;  /* bump on save format change */

    function is_valid(g) {
        /*  Check that state is valid: no states are outside minimal or maximal value. */
        if (!g || typeof g !== "object")
            return false;
        const arrays = ["abbrev", "atloc", "dseen", "dloc", "odloc", "fixed", "link", "place", "hinted", "hintlc", "prop"];
        const base = newGameState();
        for (const name of arrays) {
            if (!Array.isArray(g[name]) || g[name].length != base[name].length)
                return false;
            if (!g[name].every(v => typeof v === "number" || typeof v === "boolean"))
                return false;
        }
        for (const key of Object.keys(base)) {
            if (!(key in g) || typeof g[key] !== typeof base[key])
                return false;
        }
        if (g.abbnum == 0)
            return false;
        /*  Bounds check for locations */
        if (g.chloc < -1 || g.chloc > NLOCATIONS || g.chloc2 < -1 || g.chloc2 > NLOCATIONS ||
            g.loc < 0 || g.loc > NLOCATIONS || g.newloc < 0 || g.newloc > NLOCATIONS ||
            g.oldloc < 0 || g.oldloc > NLOCATIONS || g.oldlc2 < 0 || g.oldlc2 > NLOCATIONS)
            return false;
        for (let i = 0; i <= NDWARVES; i++) {
            if (g.dloc[i] < -1 || g.dloc[i] > NLOCATIONS || g.odloc[i] < -1 || g.odloc[i] > NLOCATIONS)
                return false;
        }
        for (let i = 0; i <= NOBJECTS; i++) {
            if (g.place[i] < -1 || g.place[i] > NLOCATIONS || g.fixed[i] < -1 || g.fixed[i] > NLOCATIONS)
                return false;
        }
        if (g.dtotal < 0 || g.dtotal > NDWARVES || g.dkill < 0 || g.dkill > NDWARVES)
            return false;
        if (g.numdie >= NDEATHS)
            return false;
        /* Recalculate tally, throw the towel if in disagreement */
        let temp_tally = 0;
        for (let treasure = 1; treasure <= NOBJECTS; treasure++) {
            if (objects[treasure].is_treasure && g.prop[treasure] == STATE_NOTFOUND)
                ++temp_tally;
        }
        if (temp_tally != g.tally)
            return false;
        /* Check that values in linked lists for objects in locations are inside bounds */
        for (let loc = 0; loc <= NLOCATIONS; loc++) {
            if (g.atloc[loc] < NO_OBJECT || g.atloc[loc] > NOBJECTS * 2)
                return false;
        }
        for (let obj = 0; obj <= NOBJECTS * 2; obj++) {
            if (g.link[obj] < NO_OBJECT || g.link[obj] > NOBJECTS * 2)
                return false;
        }
        return true;
    }

    async function suspend() {
        /*  Suspend.  Offer to save things, but charging some points (so can't win by using saved
         *  games to retry battles or to start over after learning zzword). */
        rspeak(SUSPEND_WARNING);
        if (!(await yes(arbitrary_messages[THIS_ACCEPTABLE], arbitrary_messages[OK_MAN], arbitrary_messages[OK_MAN])))
            return GO_CLEAROBJ;
        game.saved = game.saved + 5;

        let stored = false;
        if (typeof io.saveState === "function") {
            try {
                stored = io.saveState(JSON.stringify({version: SAVE_VERSION, savetime: Date.now(), game: game})) !== false;
            } catch (err) {
                stored = false;
            }
        }
        if (!stored) {
            game.saved -= 5;
            print("\nSorry, this browser will not let me keep a saved game, so nothing was saved and no points were lost.\n");
            return GO_CLEAROBJ;
        }
        rspeak(RESUME_HELP);
        throw new GameEnd("suspended");
    }

    async function resume() {
        /*  Resume.  Read a suspended game back from the browser's storage. */
        if (game.loc != 1 || game.abbrev[1] != 1) {
            rspeak(RESUME_ABANDON);
            if (!(await yes(arbitrary_messages[THIS_ACCEPTABLE], arbitrary_messages[OK_MAN], arbitrary_messages[OK_MAN])))
                return GO_CLEAROBJ;
        }
        let text = null;
        if (typeof io.loadState === "function") {
            try {
                text = io.loadState();
            } catch (err) {
                text = null;
            }
        }
        if (!text) {
            print("\nI cannot find a saved game in this browser. Say SAVE during a game to make one.\n");
            return GO_TOP;
        }
        return restore(text);
    }

    function restore(text) {
        let save = null;
        try {
            save = JSON.parse(text);
        } catch (err) {
            save = null;
        }
        if (!save || save.version === undefined) {
            print("\nThe saved game cannot be read, so I have left your game as it was.\n");
        } else if (save.version != SAVE_VERSION) {
            rspeak(VERSION_SKEW, Math.floor(save.version / 10), save.version % 10, Math.floor(SAVE_VERSION / 10), SAVE_VERSION % 10);
        } else if (is_valid(save.game)) {
            game = save.game;
        } else {
            print("\nThe saved game does not look right, so I have left your game as it was.\n");
        }
        return GO_TOP;
    }

    /*  Initialisation, ported from init.c */

    function initialise() {
        const seedval = (opts.seed !== undefined && opts.seed !== null)
            ? opts.seed
            : Math.floor(Math.random() * 2147483647);
        set_seed(seedval);

        for (let i = 1; i <= NOBJECTS; i++) {
            game.place[i] = LOC_NOWHERE;
        }

        for (let i = 1; i <= NLOCATIONS; i++) {
            if (!(locations[i].big === null || tkey[i] == 0)) {
                const k = tkey[i];
                if (T_TERMINATE(travel[k]))
                    conditions[i] |= (1 << COND_FORCED);
            }
        }

        /*  Set up the game.atloc and game.link arrays.  We'll use the drop routine, which
         *  prefaces new objects on the lists.  Since we want things in the other order, we'll run
         *  the loop backwards.  If the object is in two locs, we drop it twice.  Also, since
         *  two-placed objects are typically best described last, we'll drop them first. */
        for (let i = NOBJECTS; i >= 1; i--) {
            if (objects[i].fixd > 0) {
                drop(i + NOBJECTS, objects[i].fixd);
                drop(i, objects[i].plac);
            }
        }

        for (let i = 1; i <= NOBJECTS; i++) {
            const k = NOBJECTS + 1 - i;
            game.fixed[k] = objects[k].fixd;
            if (objects[k].plac != 0 && objects[k].fixd <= 0)
                drop(k, objects[k].plac);
        }

        /*  Treasure props are initially -1, and are set to 0 the first time they are described.
         *  game.tally keeps track of how many are not yet found, so we know when to close the
         *  cave. */
        for (let treasure = 1; treasure <= NOBJECTS; treasure++) {
            if (objects[treasure].is_treasure) {
                if (objects[treasure].inventory !== null)
                    game.prop[treasure] = STATE_NOTFOUND;
                game.tally = game.tally - game.prop[treasure];
            }
        }
        game.conds = 1 << 11;

        return seedval;
    }

    async function run() {
        /* The main program: play one game from the welcome question to the final score. */
        try {
            initialise();
            game.novice = await yes(arbitrary_messages[WELCOME_YOU], arbitrary_messages[CAVE_NEARBY], arbitrary_messages[NO_MESSAGE]);
            if (game.novice)
                game.limit = NOVICELIMIT;

            /* interpret commands until EOF or interrupt */
            for (;;) {
                // if we're supposed to move, move
                if (!(await do_move()))
                    continue;

                // get command
                if (!(await do_command()))
                    break;
            }
            /* show score and exit */
            terminate(quitgame);
        } catch (err) {
            if (err instanceof GameEnd)
                return err.reason;
            throw err;
        }
        return "finished";
    }

    return {
        run: run,
        state: () => game,
        settings: settings,
    };
}

const API = {createGame: createGame, GameEnd: GameEnd, VERSION: VERSION};
if (typeof module !== "undefined" && module.exports)
    module.exports = API;
else
    window.ColossalCave = API;

