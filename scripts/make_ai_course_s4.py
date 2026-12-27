"""AI course, Section 4: Good Prompts. See ai_course_lib.py."""
from ai_course_lib import *

SIX = ["task", "topic", "audience", "format", "length", "tone"]
METER = {"meter": SIX}
ALL = {"meter": True}

NUMBER = r"(\d+|one|two|three|four|five|six|seven|eight|nine|ten)"

RECIPE = table(["Part", "It answers", "Example words"],
               ["Task", "What should the AI do?", "Explain, list, write"],
               ["Topic", "What is it about?", "the water cycle"],
               ["Audience", "Who is it for?", "for a 10 year old"],
               ["Format", "What shape should it have?", "a list, a table"],
               ["Length", "How much?", "4 facts, 3 sentences"],
               ["Tone", "How should it sound?", "friendly, formal, funny"])

L = [
    lesson("what-is-a-prompt", "What Is a Prompt?", "Ask questions and give instructions, and see that the words you choose matter.",
        learn("Your words steer the AI", "<p>Theo runs events at Harbour Library. They type one word, <em>bees</em>, and get a reply that asks what they would like to know.</p>"
              + chat("bees") + "<p>The AI had to guess. A <strong>prompt</strong> is all you give it to work with, so your words steer the reply.</p>"),
        learn("Two kinds of prompt", "<p>A <strong>question prompt</strong> asks for an answer. An <strong>instruction prompt</strong> tells the AI to make something.</p><!--term--><!--term-->"
              "<p>Click <strong>Try it</strong> and test one of each.</p>",
              terms=[term("Question prompt", "A prompt that asks something.", "What is a volcano?"),
                     term("Instruction prompt", "A prompt that tells the AI what to do.", "Write 3 facts about bees")],
              code=["What is a volcano?", "Write 3 facts about bees"], ai={},
              cheat=cheat(("What is a volcano?", "A question gets an answer"), ("Write 3 facts about bees", "An instruction gets a result"))),
        quiz("Which of these is an instruction prompt?", ["Give me 3 tips about sleep", "Why does the Moon shine?", "What do bees collect?", "Where does rain come from?"],
             "It tells the AI what to do. The others ask a question."),
        task("Your turn: ask, then instruct", "<p>Imani wants material for a volcano display, or any topic Nibble knows.</p>"
             + steps("Send a <strong>question</strong> prompt. Start with What, Why or How.", "Send an <strong>instruction</strong> prompt. Start with Write, Give, List, Make, Tell or Explain.", "Press <strong>Submit</strong>."),
             [check("prompt_has", "Asks a question", "Send a question that starts with What, Why or How.", pattern=r"^\W*(what|whats|why|how|where|when|who|which)\b"),
              check("prompt_has", "Gives an instruction", "Send an instruction that starts with Write, Give, List, Make, Tell or Explain.", pattern=r"^\W*(please )?(write|give|list|make|tell|explain)\b")],
             ["What is a volcano?", "Write 3 facts about volcanoes"], "For example: What is a volcano? Then: Write 3 facts about volcanoes.",
             poor=[["What is a volcano?"], ["Write 3 facts about volcanoes"]]),
        learn("What you know now", "<p>Theo now says what they want, not only one word.</p>",
              remember=["A prompt is all the AI has to work from.", "A question asks for an answer. An instruction asks for something to be made."]),
    ),
    lesson("garbage-in", "Weak Prompts and Strong Prompts", "Compare a vague prompt with a clear one on the same topic.",
        learn("Same topic, different result", "<p>Both prompts are about bees. Read the two replies.</p>"
              + compare("Tell me about bees", "Write 3 facts about bees for a 9 year old as a list")
              + "<p>The strong prompt says <strong>how many</strong>, <strong>who for</strong> and <strong>what shape</strong>.</p>",
              image=pic("s4-weak-strong.svg", "A vague prompt with one detail gives a vague reply. A clear prompt with several details gives a useful reply.")),
        learn("Vague in, vague out", "<p>Computer people say <strong>garbage in, garbage out</strong>. It means poor input gives poor results.</p><!--term-->"
              "<p>A <strong>vague</strong> prompt leaves big gaps, and the AI fills them with guesses.</p>",
              terms=[term("Vague", "Not clear, with details missing.", "Tell me about bees")]),
        quiz("Why is a vague prompt a problem?", ["The AI has to guess what you want", "The AI becomes much slower", "The AI forgets the topic for good", "The computer may switch off"],
             "Missing details are filled by guesses, which may not match what you need."),
        learn("Watch the lights", "<p>Nibble has a <strong>prompt parts meter</strong>. Lights come on as you type. Real chat apps do not have this, but the same parts help there too.</p><p>Try both lines and watch.</p>",
              code=["Tell me about sleep", "3 tips on sleep for teenagers"], ai=METER),
        task("Your turn: weak, then strong", "<p>Theo wants a volcano sheet for young visitors.</p>"
             + steps("First send this weak prompt: <strong>Tell me about volcanoes</strong>.", "Then send a strong one about volcanoes. Say <strong>who it is for</strong> and <strong>how many</strong> facts or sentences you want.",
                     "Press <strong>Submit</strong>."),
             [check("prompt_has", "Sends the weak prompt", "First send: Tell me about volcanoes.", pattern=r"^\W*(tell me about (the )?)?volcanoe?s\W*$"),
              check("prompt_has", "Strong prompt about volcanoes says who it is for and how many", "Send one message about volcanoes with an audience and a number, such as for a 9 year old and 3 facts.",
                    pattern=r"(?=.*volcano)(?=.*(\bfor\b|simple|year old))(?=.*\b" + NUMBER + r"\b.*\b(facts?|points?|sentences?|words?|tips?)\b)")],
             ["Tell me about volcanoes", "Write 3 facts about volcanoes for a 9 year old"], "Try: Write 3 facts about volcanoes for a 9 year old.",
             ai=METER, poor=[["Tell me about volcanoes"], ["Tell me about volcanoes", "Volcanoes please"]]),
        learn("Try it on a real AI", "<p>You can compare the same two prompts elsewhere.</p>"
              + real("Write 3 facts about bees for a 9 year old, as a list.", "Are there 3 facts? Are the words easy enough for a 9 year old?")),
        learn("What you know now", "<p>A few extra words changed the reply a lot.</p>",
              remember=["Vague prompts make the AI guess.", "Say who it is for and how much you want."]),
    ),
    lesson("prompt-recipe", "The Prompt Recipe", "Build a prompt from six parts: task, topic, audience, format, length and tone.",
        learn("Six helpful parts", "<p>A cook follows a recipe. You can follow one for prompts.</p>" + RECIPE
              + "<p>You do not need all six every time. Add the ones that matter.</p>",
              image=pic("s4-prompt-recipe.svg", "Six parts of a prompt stacked like a recipe: task, topic, audience, format, length and tone.")),
        learn("Format and tone", "<p>Two words are new here.</p><!--term--><!--term-->",
              terms=[term("Format", "The shape of the reply.", "a table"), term("Tone", "The way the words sound.", "friendly")]),
        fill("Label the parts of this prompt: Explain volcanoes to a 10 year old as a friendly list.",
             ["Explain: the [[task]]", "volcanoes: the [[topic]]", "10 year old: the [[audience]]", "list: the [[format]]", "friendly: the [[tone]]"], ["length", "password"],
             "Explain is the job, volcanoes is the subject, the age tells who it is for, list is the shape and friendly is how it sounds.", title="Name the parts"),
        learn("Light them all", "<p>Watch the meter as Nibble reads each line.</p>", code=["Explain bees in a list", "3 funny facts about bees"], ai=METER,
              cheat=cheat(("3 facts about bees", "Topic and length"), ("...for a 10 year old", "Audience"), ("...as a table", "Format"), ("...in a friendly way", "Tone"))),
        task("Your turn: all six lights", "<p>Imani needs a water cycle handout. Write <strong>one</strong> message that lights all six parts, then press <strong>Submit</strong>.</p>"
             "<p>Include: a task word, the water cycle, who it is for, a format, how much and a tone such as <strong>friendly</strong>.</p>",
             [check("prompt_part", "All six parts in one message", "One message needs all six parts. Watch for the light that stays off.", parts=SIX, same=True),
              check("prompt_has", "Is about the water cycle", "Make the message about the water cycle.", pattern=r"water ?cycle")],
             ["Write a friendly list of 4 facts about the water cycle for a 10 year old"], "Try: Write a friendly list of 4 facts about the water cycle for a 10 year old.",
             ai=METER, poor=[["Tell me about the water cycle"], ["Write a list about the water cycle"], ["4 facts about the water cycle for a 10 year old"]]),
        learn("What you know now", "<p>You have a recipe you can use on any AI.</p>",
              remember=["Task and topic say what to do.", "Audience, format, length and tone shape the reply."]),
    ),
    lesson("context-and-examples", "Context and Examples", "Give background information and ask for, or show, an example.",
        learn("Tell it why", "<p><strong>Context</strong> is background about your situation: why you want the reply or where you will use it.</p><!--term-->"
              + compare("Explain volcanoes", "I am making a library display. Explain volcanoes with an example.")
              + "<p>A real AI can use context to choose words and details. Nibble is simpler: it notices your context but changes little because of it.</p>",
              terms=[term("Context", "Background about you or your job that helps the reply fit.", "I am making a display")]),
        learn("Examples work both ways", "<p>You can <strong>ask</strong> for an example: <em>with an example</em>.</p>"
              "<p>You can also <strong>give</strong> one to show the style you want: <em>Write it like this: Bees are busy. They love flowers.</em> Many real AI tools can copy the style. Nibble cannot.</p>"),
        quiz("Which sentence gives the AI context?", ["It is for our club display", "Write three short facts", "Make it into a table", "Use a friendly tone"],
             "It explains the situation. The others set length, format and tone."),
        learn("Ask for an example", "<p>Try these and look for the line that starts with <strong>Example</strong>.</p>",
              code=["Explain bees with an example", "Explain sleep with an example"], ai=METER,
              cheat=cheat(("It is for our display.", "Context"), ("...with an example", "Ask for an example"))),
        task("Your turn: context and an example", "<p>Theo is preparing a talk about the Moon.</p>"
             "<p>Write one message with <strong>context</strong> (start with <em>I am</em> or <em>It is for</em>) that also asks <strong>with an example</strong>. Then press <strong>Submit</strong>.</p>",
             [check("prompt_part", "Context and example in one message", "One message needs both: I am..., and with an example.", parts=["topic", "context", "example"], same=True),
              check("prompt_has", "Is about the Moon", "Make the message about the Moon.", pattern=r"\bmoon\b")],
             ["I am giving a talk. Explain the Moon with an example."], "Try: I am giving a talk. Explain the Moon with an example.",
             ai=METER, poor=[["Explain the Moon"], ["Explain the Moon with an example"], ["I am giving a talk about the Moon"]]),
        learn("What you know now", "<p>Context tells the AI about your job. Never put private details in it.</p>",
              remember=["Context says why or where you need the reply.", "You can ask for an example or show one.", "Keep personal data out of your context."]),
    ),
    lesson("limits-and-roles", "Limits and Roles", "Set rules for the reply and ask the AI to speak in a role.",
        learn("Set a limit", "<p>A <strong>limit</strong> is a rule the reply must keep.</p><!--term-->"
              + chat("Explain the Moon in under 40 words. Do not use the word Earth.")
              + "<p>Always check that the AI kept your limit. Real AI tools sometimes miss one.</p>",
              terms=[term("Limit", "A rule about what to leave out or how long to be.", "under 40 words")]),
        learn("Give it a role", "<p>A <strong>role</strong> asks the AI to write as a certain kind of person.</p><!--term-->"
              + chat("You are a tour guide. Tell me about Ancient Egypt in 3 sentences.")
              + "<p>A role changes the voice. It does not turn the AI into a real expert.</p>"
              "<p>Apps often give the AI hidden instructions before you type. This is called a <strong>system prompt</strong>.</p><!--term-->",
              terms=[term("Role", "A part you ask the AI to play.", "You are a tour guide"),
                     term("System prompt", "Instructions the app gives the AI before you type.", "Be polite and keep it short")]),
        quiz("An AI is told: You are a doctor. What is true?", ["It may sound like one but can still be wrong", "It now has real medical training", "Its advice is certain to be safe", "It can examine you through the screen"],
             "A role only changes how the reply sounds. For health, ask a real adult or doctor."),
        task("Your turn: a role and a limit", "<p>Imani wants a short online safety message for young visitors.</p>"
             "<p>Write one message that starts with <strong>You are a</strong> librarian (or another role), asks about <strong>online safety</strong> and sets a limit such as <strong>under 40 words</strong>. Then press <strong>Submit</strong>.</p>",
             [check("prompt_has", "Gives a role", "Start with You are a, then a job such as librarian.", pattern=r"\b(you are|youre|act as|pretend|imagine you are)\b"),
              check("prompt_part", "Sets a limit", "Add a limit such as under 40 words, or Do not use the word password.", parts=["limits"]),
              check("prompt_has", "One message has the role, the topic and a limit", "Put the role, online safety and the limit in the same message.",
                    pattern=r"(?=.*\b(you are|youre|act as|pretend|imagine you are)\b)(?=.*(safe|online))(?=.*(under|fewer than|less than|no more than|at most|do not|dont|without|never))")],
             ["You are a librarian. Explain online safety in under 40 words."], "Try: You are a librarian. Explain online safety in under 40 words.",
             ai=ALL, poor=[["You are a librarian. Explain online safety."], ["Explain online safety in under 40 words"]]),
        learn("What you know now", "<p>You can now fence a reply in and choose its voice.</p>",
              remember=["Limits set rules, such as a word count.", "A role changes the voice, not the facts.", "Check that the limit was kept."]),
    ),
    lesson("follow-up", "Improve It in Turns", "Change a reply with short follow-up messages instead of starting again.",
        learn("The first reply is a draft", "<p>You rarely need a perfect first prompt. Send a <strong>follow-up</strong> to change the reply.</p><!--term-->"
              + chat("Give me 6 ideas for a book club", "shorter", "Now as a mind map"),
              terms=[term("Follow-up", "A later message that changes the earlier reply.", "Make it shorter")],
              image=pic("s4-improve-in-turns.svg", "A loop: send a prompt, read the reply, say what to change, and get a better reply.")),
        learn("Useful follow-ups", "<p>Say <strong>what to change</strong>:</p>" + bullets("Make it shorter.", "Make it simpler.", "Turn it into a table.", "Add an example.")
              + "<p>Nibble also has a <strong>Try again</strong> button. It gives another version of the same request.</p>",
              code=["5 facts about volcanoes", "Make it simpler", "Turn it into a table"], ai={},
              cheat=cheat(("Make it shorter", "Change the length"), ("Make it simpler", "Change the level"), ("Turn it into a table", "Change the shape"))),
        quiz("The reply is good but too hard to read. What should you send?", ["Make it simpler", "Start a new topic", "Say it is wrong", "Make it longer"],
             "Ask for the one change you need. The topic can stay the same."),
        task("Your turn: two changes", "<p>Theo wants volcano facts that children can read.</p>"
             + steps("Ask for <strong>5 facts about volcanoes</strong>.", "Send a follow-up to make it <strong>simpler</strong>.", "Press the <strong>Try again</strong> button under the reply.", "Press <strong>Submit</strong>."),
             [check("prompt_has", "Asks for facts about volcanoes", "Ask for facts about volcanoes.", pattern=r"volcano"),
              check("prompt_has", "Follows up to make it simpler", "Then send: Make it simpler.", pattern=r"\b(simpler|simple|easier|easy)\b"),
              check("turns", "Sends at least two messages", "Send the request first, then the follow-up.", min=2),
              check("used", "Uses Try again", "Press Try again under the last reply.", act="again")],
             ["5 facts about volcanoes", "Make it simpler", act("again")], "Ask for 5 facts about volcanoes, send Make it simpler, then press Try again.",
             poor=[["5 facts about volcanoes in simple words"], ["5 facts about volcanoes", "Make it simpler"]]),
        learn("What you know now", "<p>Improving a reply is normal. People often do it several times.</p>",
              remember=["Treat the first reply as a draft.", "Change one or two things at a time.", "Read the new reply again."]),
    ),
    lesson("fix-the-prompt", "Fix the Prompt", "Repair three weak prompts from the desk.",
        learn("Three notes on the desk", "<p>Visitors left these prompts. Each one gives too little to work with.</p>"
              + table(["Weak prompt", "What is missing"], ["bees", "Task, length, audience"], ["Tell me about sleep", "Length, audience"], ["Moon stuff", "Task, length, audience"])),
        learn("One fix, worked through", "<p>Start with the weak prompt, then add what is missing.</p>"
              + compare("bees", "Give me 4 facts about bees for a 7 year old"),
              image=pic("s4-prompt-recipe.svg", "Six parts of a prompt stacked like a recipe: task, topic, audience, format, length and tone.")),
        quiz("What is the best fix for: Moon stuff?", ["Write 3 facts about the Moon for children", "Moon stuff now please", "Say something about space things", "Moon moon moon"],
             "It has a task, a topic, a length and an audience."),
        task("Your turn: repair all three", "<p>Send three better prompts, one for each topic: <strong>bees</strong>, <strong>sleep</strong> and <strong>the Moon</strong>.</p>"
             "<p>In each, give a <strong>number</strong> (such as 3 facts) and <strong>who it is for</strong> (start that part with <em>for</em>). Then press <strong>Submit</strong>.</p>",
             [check("prompt_has", "Fixes the bees prompt", "Send a message about bees with a number and for someone.",
                    pattern=r"(?=.*\bbees?\b)(?=.*\b" + NUMBER + r"\b.*\b(facts?|points?|tips?|sentences?|words?)\b)(?=.*\bfor\b)"),
              check("prompt_has", "Fixes the sleep prompt", "Send a message about sleep with a number and for someone.",
                    pattern=r"(?=.*\bsleep)(?=.*\b" + NUMBER + r"\b.*\b(facts?|points?|tips?|sentences?|words?)\b)(?=.*\bfor\b)"),
              check("prompt_has", "Fixes the Moon prompt", "Send a message about the Moon with a number and for someone.",
                    pattern=r"(?=.*\bmoon\b)(?=.*\b" + NUMBER + r"\b.*\b(facts?|points?|tips?|sentences?|words?)\b)(?=.*\bfor\b)")],
             ["3 facts about bees for children", "3 tips about sleep for teenagers", "3 facts about the Moon for children"],
             "Pattern: 3 facts about bees for children.", ai=ALL,
             poor=[["bees", "Tell me about sleep", "Moon stuff"], ["3 facts about bees for children", "3 tips about sleep for teenagers"]]),
        learn("What you know now", "<p>Fixing a prompt means asking: what did I leave out?</p>",
              remember=["Look for the missing parts.", "Add them in plain words."]),
    ),
    lesson("section-4-quiz-and-project", "Section 4 Quiz and Project", "Check what you know, then write a strong prompt for a real job at the desk.",
        quiz("Which prompt is the strongest?", ["List 3 facts about bees for a 9 year old", "Tell me some things", "Bees please, thank you", "Say a lot about insects"],
             "It has a task, a topic, a length and an audience."),
        quiz("In a prompt, what does the audience part tell the AI?", ["Who the reply is for", "What shape it should be", "How long it should be", "Which job to do"],
             "Audience is the reader or listener."),
        quiz("Which part is: as a table?", ["Format", "Tone", "Context", "Topic"], "A table is a shape for the reply."),
        quiz("What is context?", ["Background about your situation", "The number of words you want", "A button that repeats the reply", "The name of the AI"],
             "Context helps the reply fit your job."),
        quiz("The reply is too long. What is a good next step?", ["Send a follow-up asking for less", "Close the app and give up", "Send the same prompt ten times", "Accept it without reading"],
             "A short follow-up changes just what you need."),
        task("Project: a safety leaflet", "<p>Imani needs a leaflet text about <strong>staying safe online</strong> for young visitors.</p>"
             + steps("Write one message about online safety with an <strong>audience</strong>, a <strong>format</strong>, a <strong>length</strong> and a <strong>tone</strong>.",
                     "Send one <strong>follow-up</strong> to improve it, such as Make it shorter.",
                     "In <strong>My answer</strong>, say in at least 8 words why your first prompt was a good one.", "Press <strong>Submit</strong>."),
             [check("prompt_part", "Audience, format, length and tone in one message", "One message needs who it is for, a shape, how much and a tone.", parts=["topic", "audience", "format", "length", "tone"], same=True),
              check("prompt_has", "Is about staying safe online", "Make it about staying safe online.", pattern=r"online safety|safe(ty)? online|staying safe|password"),
              check("turns", "Sends a follow-up", "Send one more message to improve the reply.", min=2),
              check("answer_has", "Explains the choice in 8 words or more", "Write at least 8 words in My answer about your prompt.", pattern=r"^\W*(\S+\s+){7,}\S+")],
             ["Write a friendly list of 3 tips about online safety for young children", "Make it shorter",
              act("answer", text="It was good because I said who it was for and how many.")],
             "Try: Write a friendly list of 3 tips about online safety for young children. Then: Make it shorter.",
             ai={"meter": SIX, "answer": "Why was your first prompt a good one?"}, project=True,
             poor=[["Tell me about online safety", "shorter", act("answer", text="It was good because I said who it was for and how many.")],
                   ["Write a friendly list of 3 tips about online safety for young children"]]),
        learn("Leaflet done", "<p>Imani prints the leaflet. In Section 5 you will ask for pictures, pages and sound.</p>"),
    ),
]

if __name__ == "__main__":
    write(4, L)
