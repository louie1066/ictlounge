/* Topic packs for Nibble, the scripted practice AI in the AI course (ages 12+).
   Facts are fixed text. easy[i] and teen[i] say the same thing at two levels. */
(function (root, factory) {
  var topics = factory();
  if (typeof module === 'object' && module.exports) module.exports = topics;
  if (root) root.AiTopics = topics;
}(typeof window !== 'undefined' ? window : null, function () {
  'use strict';

  // q(question, options, index of the right option, reason)
  function q(question, options, answer, why) {
    return { q: question, options: options, answer: answer, why: why };
  }
  // c(front, back) makes one flash card
  function c(front, back) { return { front: front, back: back }; }
  // b(title, items) makes one mind map branch
  function b(t, items) { return { t: t, items: items }; }

  return [
    {
      id: 'volcanoes',
      name: 'volcanoes',
      also: ['volcano', 'volcanos', 'volcanoe', 'volcanic', 'volacno', 'volcaneos', 'eruption', 'eruptions', 'lava', 'magma'],
      means: 'A volcano is an opening in the ground where melted rock, ash and gas can escape.',
      easy: [
        'A volcano is an opening where hot melted rock can come out.',
        'Melted rock under the ground is called magma.',
        'Magma that reaches the surface is called lava.',
        'Cooled lava turns into solid rock.',
        'Volcanoes can throw ash high into the sky.',
        'Many volcanoes are around the edge of the Pacific Ocean.',
        'Mauna Loa in Hawaii is the largest active volcano on Earth.',
        'Scientists watch volcanoes to warn people about danger.'
      ],
      teen: [
        'A volcano is a vent in the Earth\'s crust where molten rock, ash and gas can escape.',
        'Molten rock stored below the surface is called magma, and it rises because it is lighter than solid rock.',
        'Once magma erupts onto the surface, scientists call it lava.',
        'As lava cools it becomes solid igneous rock, often with small crystals inside.',
        'Explosive eruptions can throw fine ash miles into the air, where winds may carry it around the world.',
        'Many active volcanoes lie around the Pacific Ocean in a zone known as the Ring of Fire.',
        'Mauna Loa in Hawaii is the largest active volcano on Earth, rising over 4 km above sea level.',
        'Scientists monitor earthquakes, gases and ground movement at volcanoes to help warn people of eruptions.'
      ],
      map: [
        b('Inside', ['Magma', 'Vent', 'Crater']),
        b('Eruptions', ['Lava flows', 'Ash clouds', 'Gases']),
        b('Where', ['Ring of Fire', 'Plate edges', 'Under the sea']),
        b('Safety', ['Scientists watch', 'Warnings', 'Evacuation'])
      ],
      quiz: [
        q('What is melted rock called while it is underground?', ['Lava', 'Magma', 'Ash', 'Granite'], 1, 'It is called magma until it reaches the surface.'),
        q('What is melted rock called once it has erupted?', ['Magma', 'Steam', 'Lava', 'Soil'], 2, 'Magma that comes out of a volcano is called lava.'),
        q('Where is the Ring of Fire?', ['Around the Pacific Ocean', 'Across the North Pole', 'Around the Mediterranean', 'Along the River Nile'], 0, 'Many volcanoes and earthquakes happen around the Pacific.'),
        q('What does lava become when it cools?', ['Sand', 'Ice', 'Coal', 'Solid rock'], 3, 'Cooled lava hardens into rock.'),
        q('Which is the largest active volcano on Earth?', ['Mount Etna', 'Mount Fuji', 'Mauna Loa', 'Vesuvius'], 2, 'Mauna Loa in Hawaii is the largest active volcano.')
      ],
      cards: [
        c('Magma', 'Melted rock below the ground'),
        c('Lava', 'Melted rock that has erupted onto the surface'),
        c('Vent', 'An opening where material escapes'),
        c('Crater', 'A bowl shaped hollow, often at the top'),
        c('Ring of Fire', 'A zone of volcanoes around the Pacific Ocean'),
        c('Igneous rock', 'Rock made when melted rock cools')
      ],
      plan: [
        'Learn the words magma, lava, vent and crater.',
        'Draw a volcano cut in half and label each part.',
        'Find the Ring of Fire on a world map.',
        'Read about one famous volcano and note three facts.',
        'Cover your notes and explain an eruption out loud.'
      ],
      ideas: [
        'Build a model volcano from card and clay.',
        'Make a map of five well known volcanoes.',
        'Write a diary entry by a scientist watching a volcano.',
        'Design a poster about what to do after a warning.',
        'Compare two volcanoes with different shapes.',
        'Draw a comic showing magma rising and erupting.'
      ],
      example: 'Kilauea in Hawaii is one of the most active volcanoes on Earth.',
      mistakes: [
        'Some people think magma and lava are in the same place, but magma is underground and lava is at the surface.',
        'Some people think every volcano is a tall pointed cone, but many are wide with gentle slopes.'
      ]
    },
    {
      id: 'water-cycle',
      name: 'the water cycle',
      also: ['water cycle', 'watercycle', 'water cycel', 'hydrological cycle', 'evaporation', 'condensation', 'precipitation'],
      means: 'The water cycle is the constant movement of water between the land, sea and sky.',
      easy: [
        'Water keeps moving between the land, the sea and the sky.',
        'The Sun warms water and turns some into an invisible gas.',
        'Water gas cools high up and forms tiny drops in clouds.',
        'Water falls from clouds as rain, snow or hail.',
        'Some rain flows over the ground into rivers.',
        'Some water soaks into the ground.',
        'Plants release water into the air through their leaves.',
        'Most of the water on Earth is in the oceans.'
      ],
      teen: [
        'The water cycle is the continuous movement of water between oceans, land and the atmosphere.',
        'Energy from the Sun drives evaporation, which changes liquid water into water vapour.',
        'Rising water vapour cools and condenses into tiny droplets or ice crystals that form clouds.',
        'Precipitation returns water to the surface as rain, snow, sleet or hail.',
        'Surface runoff carries water over land into streams, rivers, lakes and eventually the sea.',
        'Infiltration moves water into the soil, where some of it becomes groundwater stored in rock.',
        'Transpiration is the process by which plants release water vapour through their leaves.',
        'The oceans hold about 97 per cent of all the water on Earth.'
      ],
      map: [
        b('Going up', ['Evaporation', 'Transpiration', 'Sun\'s heat']),
        b('In the sky', ['Water vapour', 'Condensation', 'Clouds']),
        b('Coming down', ['Rain', 'Snow', 'Hail']),
        b('On the land', ['Rivers', 'Groundwater', 'Oceans'])
      ],
      quiz: [
        q('What gives the water cycle most of its energy?', ['The Moon', 'The wind', 'The Sun', 'The soil'], 2, 'Heat from the Sun makes water evaporate.'),
        q('What is it called when water vapour turns into droplets?', ['Condensation', 'Evaporation', 'Infiltration', 'Transpiration'], 0, 'Cooling vapour condenses into droplets.'),
        q('Where is most of the water on Earth?', ['In rivers', 'In clouds', 'In lakes', 'In the oceans'], 3, 'The oceans hold about 97 per cent of it.'),
        q('How do plants add water to the air?', ['Infiltration', 'Transpiration', 'Precipitation', 'Condensation'], 1, 'Water leaves through their leaves.'),
        q('Which of these is precipitation?', ['Steam from soil', 'Falling snow', 'A flowing river', 'Water in rock'], 1, 'Precipitation is water falling from the sky.')
      ],
      cards: [
        c('Evaporation', 'Liquid water turning into water vapour'),
        c('Condensation', 'Water vapour turning into liquid drops'),
        c('Precipitation', 'Rain, snow, sleet or hail'),
        c('Transpiration', 'Plants releasing water vapour from leaves'),
        c('Runoff', 'Water flowing over the land'),
        c('Groundwater', 'Water stored under the ground')
      ],
      plan: [
        'Learn what each of the main stages means.',
        'Draw the cycle with arrows and labels.',
        'Put a lid on a warm cup with an adult and watch drops form.',
        'Test yourself by covering the labels.',
        'Explain the journey of one raindrop to someone.'
      ],
      ideas: [
        'Write a story told by a drop of water.',
        'Make a wheel that turns to show each stage.',
        'Keep a rain diary for two weeks.',
        'Draw a giant class poster of the cycle.',
        'Make up actions for each stage.',
        'Compare the weather in two different places.'
      ],
      example: 'A puddle that disappears on a sunny day has mostly evaporated or soaked away.',
      mistakes: [
        'Some people think clouds are made of water vapour, but clouds are tiny water drops or ice crystals.',
        'Some people think the cycle has a start and an end, but it keeps going round.'
      ]
    },
    {
      id: 'moon',
      name: 'the Moon',
      also: ['moon', 'the moon', 'lunar', 'moons phases', 'phases of the moon', 'moon landing', 'mooon'],
      means: 'The Moon is the large natural object that travels around the Earth.',
      easy: [
        'The Moon travels around the Earth.',
        'The Moon does not make its own light.',
        'The Moon seems to change shape during the month.',
        'The same side of the Moon always faces the Earth.',
        'The Moon is covered with many craters.',
        'Neil Armstrong was the first person to walk on the Moon.',
        'Twelve people have walked on the Moon.',
        'The pull of the Moon helps to make tides.'
      ],
      teen: [
        'The Moon is Earth\'s only natural satellite and takes about 27 days to orbit our planet.',
        'Moonlight is sunlight reflected from the surface, because the Moon makes no light of its own.',
        'The phases happen because we see different amounts of the sunlit half as the Moon orbits.',
        'The Moon spins once in the same time it takes to orbit, so one side always faces Earth.',
        'Craters across the surface were mostly made by space rocks crashing into the Moon.',
        'In July 1969 Neil Armstrong became the first person to walk on the Moon, during Apollo 11.',
        'Twelve astronauts walked on the Moon during NASA\'s Apollo missions between 1969 and 1972.',
        'The Moon\'s gravity is the main cause of the tides in Earth\'s oceans.'
      ],
      map: [
        b('Movement', ['Orbits Earth', 'About 27 days', 'Same face to us']),
        b('Surface', ['Craters', 'Dust and rock', 'Dark flat areas']),
        b('Phases', ['New Moon', 'Half Moon', 'Full Moon']),
        b('Exploring', ['Apollo 11', 'Moon rocks', 'Robot probes'])
      ],
      quiz: [
        q('Why does the Moon shine?', ['It is very hot', 'It makes electricity', 'It reflects sunlight', 'It glows like a star'], 2, 'The Moon reflects light from the Sun.'),
        q('Who first walked on the Moon?', ['Neil Armstrong', 'Buzz Aldrin', 'Yuri Gagarin', 'Alan Shepard'], 0, 'Neil Armstrong stepped onto it in 1969.'),
        q('About how long does one orbit of the Earth take?', ['1 day', '7 days', '100 days', '27 days'], 3, 'One orbit takes about 27 days.'),
        q('What made most of the craters?', ['Heavy rain', 'Space rocks', 'Strong winds', 'Moving ice'], 1, 'Rocks from space hit the surface.'),
        q('What does the Moon\'s pull mainly cause on Earth?', ['Earthquakes', 'Seasons', 'Tides', 'Rainbows'], 2, 'The Moon is the main cause of tides.')
      ],
      cards: [
        c('Orbit', 'The path of one object around another in space'),
        c('Satellite', 'An object that orbits a planet'),
        c('Crater', 'A round hollow left by an impact'),
        c('Phases', 'The changing shapes we see'),
        c('Apollo 11', 'The 1969 mission with the first Moon walk'),
        c('Tide', 'The regular rise and fall of the sea')
      ],
      plan: [
        'Learn the words orbit, satellite, crater and phase.',
        'Look at the Moon on clear evenings and sketch it.',
        'Use a lamp and a ball to show the phases.',
        'Make a short timeline of Moon exploration.',
        'Quiz yourself on your notes after two days.'
      ],
      ideas: [
        'Keep a Moon diary for a month.',
        'Design a base where people could live on the Moon.',
        'Make craters by dropping marbles into a tray of flour.',
        'Write a postcard home from an astronaut.',
        'Make a flip book of the phases.',
        'Draw a poster about the Apollo missions.'
      ],
      example: 'At full Moon we see the whole of the sunlit side.',
      mistakes: [
        'Some people think the phases are caused by the Earth\'s shadow, but that shadow only causes a lunar eclipse.',
        'Some people call the far side the dark side, but sunlight reaches it too.'
      ]
    },
    {
      id: 'sleep',
      name: 'sleep',
      also: ['sleeping', 'sleep well', 'slepp', 'sleeep', 'bedtime', 'going to bed', 'good nights sleep'],
      means: 'Sleep is the regular time when your body and mind rest and recover.',
      easy: [
        'Sleep gives your body and brain time to rest.',
        'Children aged 6 to 12 need 9 to 12 hours of sleep.',
        'Teenagers need 8 to 10 hours of sleep each night.',
        'Good sleep helps you pay attention at school.',
        'Sleep helps you remember what you have learned.',
        'A regular bedtime helps you fall asleep.',
        'Bright screens can make it harder to fall asleep.',
        'A dark, quiet bedroom helps you sleep well.'
      ],
      teen: [
        'Sleep is essential for physical health, growth and the way the brain works.',
        'Health experts advise that children aged 6 to 12 sleep 9 to 12 hours in every 24.',
        'Teenagers aged 13 to 18 are advised to sleep 8 to 10 hours in every 24.',
        'Getting enough sleep supports concentration, mood and the ability to learn.',
        'During sleep the brain processes new information, which helps you form memories.',
        'Going to bed and waking at similar times each day helps keep your body clock steady.',
        'Putting screens away an hour before bed can make it easier to fall asleep.',
        'A bedroom that is dark, quiet and comfortably cool makes good sleep more likely.'
      ],
      map: [
        b('Why sleep', ['Rest', 'Memory', 'Good mood']),
        b('Routine', ['Same bedtime', 'Same wake time', 'Calm wind down']),
        b('Bedroom', ['Dark', 'Quiet', 'Comfortable']),
        b('Before bed', ['Screens away', 'Read a book', 'Relax'])
      ],
      quiz: [
        q('How much sleep are teenagers advised to get?', ['4 to 5 hours', '8 to 10 hours', '12 to 14 hours', '6 to 7 hours'], 1, 'The advice for ages 13 to 18 is 8 to 10 hours.'),
        q('Which helps you fall asleep?', ['A regular bedtime', 'A bright screen', 'A loud television', 'A late game'], 0, 'A routine tells your body it is time to rest.'),
        q('What does sleep help your brain do?', ['Grow new ears', 'Stop working', 'Store memories', 'Forget your name'], 2, 'Sleep helps the brain form memories.'),
        q('What is a good thing to do before bed?', ['Play a fast game', 'Watch videos', 'Do a sprint', 'Read a book'], 3, 'Quiet activities help you wind down.'),
        q('What kind of bedroom is best for sleep?', ['Bright and busy', 'Warm and noisy', 'Dark and quiet', 'Lit by screens'], 2, 'Darkness and quiet help you stay asleep.')
      ],
      cards: [
        c('Body clock', 'Your natural daily timing for sleep and waking'),
        c('Routine', 'Things you do in the same order each day'),
        c('Teen sleep', '8 to 10 hours a night is advised'),
        c('Wind down', 'Calm time before bed'),
        c('Screens', 'Best put away an hour before bed'),
        c('Memory', 'Sleep helps you keep what you learn')
      ],
      plan: [
        'Note when you go to bed and wake up for a week.',
        'Pick a bedtime that leaves enough time to sleep.',
        'Choose a calm activity for the last hour.',
        'Leave screens outside the bedroom if you can.',
        'After a week, notice how you feel in the morning.'
      ],
      ideas: [
        'Make a bedtime routine chart.',
        'Design a poster about screens before bed.',
        'Write a list of calm things to do in the evening.',
        'Keep a simple sleep diary.',
        'Plan a quiet corner for reading.',
        'Make a comic about a tired student and a rested one.'
      ],
      example: 'A student might put their phone away at 8.30, read, and switch off the light at 9.30.',
      mistakes: [
        'Some people think a long lie in fully makes up for late nights, but a steady routine works better.',
        'Some people think scrolling in bed helps them relax, but it often keeps them awake longer.'
      ]
    },
    {
      id: 'lunch',
      name: 'healthy lunches',
      also: ['healthy lunch', 'healthy lunches', 'healthy food', 'healthy eating', 'lunch', 'lunchbox', 'packed lunch', 'healty lunch', 'helthy lunch'],
      means: 'A healthy lunch is a midday meal with a good mix of different foods and a drink.',
      easy: [
        'A healthy lunch has a mix of different foods.',
        'Try to eat at least five portions of fruit and vegetables daily.',
        'Bread, rice, pasta and potatoes give you energy.',
        'Beans, eggs, fish and meat help your body grow.',
        'Milk, cheese and yoghurt help keep bones strong.',
        'Water is a great drink to have with lunch.',
        'Sugary snacks are best kept for now and then.',
        'Washing your hands before eating helps stop germs spreading.'
      ],
      teen: [
        'A balanced lunch combines foods from several groups rather than relying on just one.',
        'Health advice is to eat at least five portions of a variety of fruit and vegetables every day.',
        'Starchy foods such as bread, rice, pasta and potatoes provide energy, and wholegrain types add fibre.',
        'Protein foods such as beans, pulses, eggs, fish and meat support growth and repair.',
        'Dairy foods and fortified alternatives are useful sources of calcium for bones and teeth.',
        'Aim for six to eight glasses of fluid a day, with water as an excellent choice.',
        'Foods high in sugar, salt or saturated fat are best eaten less often and in small amounts.',
        'Washing your hands before preparing or eating food reduces the spread of germs.'
      ],
      map: [
        b('Fruit and veg', ['Carrot sticks', 'An apple', 'Salad']),
        b('Starchy foods', ['Wholemeal bread', 'Rice', 'Pasta']),
        b('Protein', ['Beans', 'Eggs', 'Fish']),
        b('Drinks', ['Water', 'Milk', 'Refill bottle'])
      ],
      quiz: [
        q('How many portions of fruit and vegetables a day are advised?', ['At least one', 'At least five', 'Exactly two', 'No more than three'], 1, 'The advice is at least five a day.'),
        q('Which is a starchy food?', ['Rice', 'Cheese', 'Cucumber', 'Egg'], 0, 'Rice is a starchy food that gives energy.'),
        q('Which is a good everyday drink with lunch?', ['Fizzy cola', 'Energy drink', 'Water', 'Sweet syrup'], 2, 'Water hydrates you without added sugar.'),
        q('Which food is a good source of protein?', ['Lettuce', 'Jam', 'Apple', 'Beans'], 3, 'Beans are rich in protein.'),
        q('What should you do before making your lunch?', ['Skip breakfast', 'Wash your hands', 'Open a window', 'Add more salt'], 1, 'Clean hands help stop germs spreading.')
      ],
      cards: [
        c('Balanced meal', 'A meal with a good mix of food groups'),
        c('Portion', 'An amount of food served to one person'),
        c('Fibre', 'Part of plant foods that helps digestion'),
        c('Protein', 'Helps the body grow and repair'),
        c('Calcium', 'Helps build strong bones and teeth'),
        c('Hydration', 'Having enough fluid')
      ],
      plan: [
        'List the main food groups.',
        'Pick one food you like from each group.',
        'Plan five different lunches for a school week.',
        'Check for any allergies with an adult.',
        'Make one of your lunches and see how you like it.'
      ],
      ideas: [
        'A wholemeal wrap with hummus and grated carrot.',
        'Pasta salad with beans and peppers.',
        'A boiled egg, pitta bread and cucumber.',
        'Plain yoghurt with berries.',
        'Vegetable soup with a bread roll.',
        'Rice with tuna, sweetcorn and tomatoes.'
      ],
      example: 'A cheese and salad sandwich, an apple and a bottle of water makes a simple lunch.',
      mistakes: [
        'Some people think frozen or tinned fruit and vegetables do not count, but they can.',
        'Some people think one special food makes a diet healthy, but variety matters most.'
      ]
    },
    {
      id: 'plastic',
      name: 'plastic in the sea',
      also: ['plastic in the sea', 'plastic in the ocean', 'ocean plastic', 'sea plastic', 'plastic pollution', 'plastics', 'microplastics', 'marine litter', 'plastik'],
      means: 'Plastic in the sea is rubbish made of plastic that has ended up in the ocean.',
      easy: [
        'Lots of plastic rubbish ends up in the sea.',
        'Much of the plastic in the sea starts on land.',
        'Rivers and wind can carry litter into the ocean.',
        'Plastic breaks into smaller and smaller pieces.',
        'Very tiny pieces of plastic are called microplastics.',
        'Sea animals can swallow plastic or get tangled in it.',
        'Reusing bags and bottles means less plastic waste.',
        'Beach cleans remove litter before the tide takes it away.'
      ],
      teen: [
        'Plastic is the most common type of debris found in the ocean.',
        'A large share of marine plastic comes from human activity on land, as well as from fishing gear.',
        'Rivers, drains and wind can transport litter long distances from towns to the sea.',
        'Sunlight and waves break large items into smaller pieces that can remain for a very long time.',
        'Microplastics are pieces of plastic smaller than five millimetres across.',
        'Marine wildlife can be harmed by eating plastic or becoming trapped in nets and loops.',
        'Reducing single use plastic and reusing items cuts the amount of waste that can escape.',
        'Beach cleans remove debris and can also help researchers record what kinds of litter are found.'
      ],
      map: [
        b('Sources', ['Litter', 'Rivers', 'Fishing gear']),
        b('Effects', ['Tangled animals', 'Eaten by wildlife', 'Spoiled beaches']),
        b('Tiny pieces', ['Microplastics', 'Under 5 mm', 'Hard to remove']),
        b('Actions', ['Reduce', 'Reuse', 'Recycle'])
      ],
      quiz: [
        q('What are microplastics?', ['Plastic boats', 'Tiny plastic pieces', 'Small sea animals', 'Types of seaweed'], 1, 'They are plastic pieces under five millimetres.'),
        q('How can litter from a town reach the sea?', ['Through rivers', 'Through sunlight', 'Through the Moon', 'Through clouds'], 0, 'Rivers and wind carry litter to the ocean.'),
        q('Which action helps most to cut plastic waste?', ['Burying bottles', 'Buying extra bags', 'Using items again', 'Dropping litter'], 2, 'Reusing means less is thrown away.'),
        q('What happens to plastic in the sea over time?', ['It turns into sand', 'It quickly vanishes', 'It becomes salt', 'It breaks into bits'], 3, 'Large pieces break into smaller ones.'),
        q('How can plastic harm sea animals?', ['By warming them', 'By tangling them', 'By teaching them', 'By lighting them'], 1, 'Animals can get caught in it or swallow it.')
      ],
      cards: [
        c('Marine debris', 'Human made rubbish in the sea or waterways'),
        c('Microplastics', 'Plastic pieces smaller than 5 mm'),
        c('Single use', 'Made to be used once and thrown away'),
        c('Reuse', 'Use an item again'),
        c('Recycle', 'Turn used material into something new'),
        c('Ghost net', 'Lost fishing net that can still trap animals')
      ],
      plan: [
        'Find out where litter in your area can end up.',
        'List the plastic you use in one day.',
        'Choose two items you could swap or reuse.',
        'Make notes on how plastic affects wildlife.',
        'Share one change with your family or class.'
      ],
      ideas: [
        'Run a reusable bottle week.',
        'Make a poster that follows a bottle from street to sea.',
        'Count the litter types found around school grounds with an adult.',
        'Create art from clean plastic lids.',
        'Write to a local group about adding more bins.',
        'Plan a litter pick with gloves and an adult.'
      ],
      example: 'A crisp packet dropped in the street can wash into a drain, then a river, then the sea.',
      mistakes: [
        'Some people picture the Great Pacific Garbage Patch as a solid island, but it is mostly spread out pieces.',
        'Some people think recycling alone solves the problem, but using less plastic matters too.'
      ]
    },
    {
      id: 'bees',
      name: 'bees',
      also: ['bee', 'honey bee', 'honeybee', 'honeybees', 'honey bees', 'bumblebee', 'bumble bees', 'beehive', 'pollinators', 'beees'],
      means: 'Bees are flying insects that feed on nectar and pollen from flowers.',
      easy: [
        'Bees are insects that visit flowers for food.',
        'Bees carry pollen from one flower to another.',
        'There are over 20,000 kinds of bee in the world.',
        'Many kinds of bee live alone, not in a hive.',
        'Honey bees make honey from the nectar of flowers.',
        'A honey bee colony usually has one queen.',
        'Worker honey bees are all female.',
        'Honey bees dance to show others where to find food.'
      ],
      teen: [
        'Bees are insects that collect nectar for energy and pollen for protein.',
        'By moving pollen between flowers, bees pollinate many wild plants and food crops.',
        'Scientists have described more than 20,000 species of bee worldwide.',
        'Most bee species are solitary, with each female building and supplying her own nest.',
        'Honey bees turn nectar into honey and store it in wax combs as food for the colony.',
        'A honey bee colony normally has a single queen, who lays the eggs.',
        'Worker honey bees are females that gather food, care for young and defend the nest.',
        'A honey bee\'s waggle dance tells nest mates the direction and distance of a food source.'
      ],
      map: [
        b('Body', ['Five eyes', 'Four wings', 'Six legs']),
        b('Colony', ['Queen', 'Workers', 'Drones']),
        b('Food', ['Nectar', 'Pollen', 'Honey']),
        b('Helping bees', ['Plant flowers', 'Leave wild areas', 'Avoid sprays'])
      ],
      quiz: [
        q('What do bees move from flower to flower?', ['Sand', 'Seeds', 'Pollen', 'Leaves'], 2, 'Moving pollen helps plants make seeds.'),
        q('How many queens does a honey bee colony normally have?', ['One', 'Ten', 'Fifty', 'None'], 0, 'There is normally a single queen.'),
        q('How do honey bees share where food is?', ['By singing songs', 'By drawing maps', 'By changing colour', 'By doing a dance'], 3, 'The waggle dance shows direction and distance.'),
        q('Which bees are the workers in a honey bee colony?', ['Males', 'Females', 'Only queens', 'Only drones'], 1, 'All worker honey bees are female.'),
        q('How do most kinds of bee live?', ['In huge hives', 'In the sea', 'On their own', 'In bird nests'], 2, 'Most bee species are solitary.')
      ],
      cards: [
        c('Nectar', 'Sweet liquid made by flowers'),
        c('Pollen', 'Fine powder that plants need to make seeds'),
        c('Pollination', 'Moving pollen from one flower part to another'),
        c('Colony', 'A group of bees living together'),
        c('Drone', 'A male honey bee'),
        c('Waggle dance', 'A honey bee signal that shows where food is')
      ],
      plan: [
        'Learn what nectar, pollen and pollination mean.',
        'Draw a bee and label its main parts.',
        'Compare honey bees with solitary bees.',
        'Watch bees on flowers from a safe distance.',
        'Write five facts from memory and check them.'
      ],
      ideas: [
        'Plant a pot of flowers that bees like.',
        'Make a poster about different kinds of bee.',
        'Draw a comic about a worker bee\'s day.',
        'Act out the waggle dance.',
        'List foods that depend on pollinators.',
        'Survey which flowers get the most visits.'
      ],
      example: 'A bee visiting apple blossom can carry pollen that helps apples to grow.',
      mistakes: [
        'Some people think all bees make honey to harvest, but most kinds do not.',
        'Some people think every bee lives in a hive, but most kinds nest alone.'
      ]
    },
    {
      id: 'egypt',
      name: 'Ancient Egypt',
      also: ['ancient egypt', 'egypt', 'egyptians', 'ancient egyptians', 'pharaoh', 'pharoah', 'pharaohs', 'pyramids', 'pyramid', 'mummies', 'egipt'],
      means: 'Ancient Egypt was a civilisation that grew up along the River Nile thousands of years ago.',
      easy: [
        'Ancient Egyptians lived along the River Nile.',
        'The Nile flooded each year and helped crops grow.',
        'Kings of Ancient Egypt were called pharaohs.',
        'The Great Pyramid at Giza was built for King Khufu.',
        'The Great Pyramid is about 4,500 years old.',
        'Egyptians wrote with picture signs called hieroglyphs.',
        'Egyptians made paper like sheets from the papyrus plant.',
        'Egyptians preserved some dead bodies as mummies.'
      ],
      teen: [
        'Ancient Egyptian civilisation developed along the Nile, which flows north into the Mediterranean Sea.',
        'The yearly Nile flood left rich soil on the fields, which made farming possible in a desert land.',
        'Pharaohs ruled Egypt and were seen as having a special link with the gods.',
        'The Great Pyramid at Giza was built as a tomb for the pharaoh Khufu.',
        'Built about 4,500 years ago, the Great Pyramid is the largest of the pyramids at Giza.',
        'The Rosetta Stone, found in 1799, gave scholars the key to reading hieroglyphs.',
        'Papyrus, made from a reed like plant, gave scribes a light surface to write on.',
        'Mummification preserved bodies because Egyptians believed this mattered for life after death.'
      ],
      map: [
        b('The Nile', ['Yearly flood', 'Farming', 'Boats']),
        b('Rulers', ['Pharaohs', 'Khufu', 'Tutankhamun']),
        b('Writing', ['Hieroglyphs', 'Scribes', 'Papyrus']),
        b('Beliefs', ['Many gods', 'Mummies', 'Tombs'])
      ],
      quiz: [
        q('Which river was vital to Ancient Egypt?', ['Amazon', 'Thames', 'Nile', 'Danube'], 2, 'People farmed beside the Nile.'),
        q('What was an Egyptian king called?', ['Pharaoh', 'Emperor', 'Consul', 'Chieftain'], 0, 'Egyptian rulers are known as pharaohs.'),
        q('Which object helped scholars read hieroglyphs?', ['The Sphinx', 'A gold mask', 'A clay pot', 'The Rosetta Stone'], 3, 'It carries the same decree in three scripts.'),
        q('For whom was the Great Pyramid built?', ['Cleopatra', 'Khufu', 'Ramses II', 'Tutankhamun'], 1, 'It was built as the tomb of Khufu.'),
        q('What was papyrus mainly used for?', ['Building walls', 'Making coins', 'Writing on', 'Cooking food'], 2, 'Sheets of papyrus were used for writing.')
      ],
      cards: [
        c('Pharaoh', 'A ruler of Ancient Egypt'),
        c('Hieroglyphs', 'Picture signs used in Egyptian writing'),
        c('Papyrus', 'A plant used to make writing sheets'),
        c('Scribe', 'A person trained to read and write'),
        c('Mummy', 'A body preserved after death'),
        c('Rosetta Stone', 'The stone that helped unlock hieroglyphs')
      ],
      plan: [
        'Find Egypt and the Nile on a map.',
        'Make a simple timeline with a few key events.',
        'Learn the meaning of five key words.',
        'Choose one topic, such as pyramids or writing.',
        'Explain your topic to someone in two minutes.'
      ],
      ideas: [
        'Write your initials in picture signs of your own.',
        'Build a pyramid from sugar cubes or card.',
        'Write a diary entry by a young scribe.',
        'Draw a map of farms along the Nile.',
        'Design a museum label for a real object.',
        'Compare a school day now with a scribe\'s training.'
      ],
      example: 'The Rosetta Stone, now in the British Museum, has writing in three scripts.',
      mistakes: [
        'Some people think hieroglyphs were only pictures of things, but many signs stood for sounds.',
        'Some people think all pharaohs were buried in pyramids, but many later ones had hidden rock tombs.'
      ]
    },
    {
      id: 'internet',
      name: 'how the internet works',
      also: ['internet', 'the internet', 'how the internet works', 'how does the internet work', 'intenet', 'interent', 'the web', 'routers', 'wifi', 'wi-fi'],
      means: 'The internet is a huge network of networks that lets computers around the world share data.',
      easy: [
        'The internet connects computers all around the world.',
        'Messages travel across the internet in small pieces called packets.',
        'Routers pass packets along towards the right place.',
        'Every device on a network has a number called an IP address.',
        'A server is a computer that provides things to others.',
        'Cables under the sea carry messages between countries.',
        'Wi-Fi links devices to a network without a cable.',
        'The web is one service that uses the internet.'
      ],
      teen: [
        'The internet is a global network of networks that follow shared rules called protocols.',
        'Data is split into packets, which are reassembled in the right order at the destination.',
        'Routers read the destination of each packet and forward it along a suitable path.',
        'An IP address identifies where data should go, and DNS finds the address for a domain name.',
        'A server stores or processes data and responds to requests from client devices such as phones.',
        'Submarine cables carry about 99 per cent of the internet traffic that crosses between countries.',
        'Wi-Fi uses radio waves to connect devices to a router, which links to the wider internet.',
        'The World Wide Web is a system of linked pages, and it is only one use of the internet.'
      ],
      map: [
        b('Hardware', ['Routers', 'Cables', 'Servers']),
        b('Data', ['Packets', 'IP addresses', 'Protocols']),
        b('Connecting', ['Wi-Fi', 'Mobile data', 'Fibre']),
        b('Services', ['The web', 'Email', 'Video calls'])
      ],
      quiz: [
        q('What is data split into before it is sent?', ['Folders', 'Packets', 'Pixels', 'Pages'], 1, 'Small packets travel and are put back together.'),
        q('What does a router do?', ['Forwards packets', 'Prints pages', 'Stores photos', 'Charges phones'], 0, 'Routers send packets on towards their destination.'),
        q('What does DNS help to find?', ['A lost cable', 'A new password', 'An IP address', 'A free screen'], 2, 'DNS matches domain names to IP addresses.'),
        q('How does most internet data cross oceans?', ['By aircraft', 'By satellite', 'By radio mast', 'By undersea cable'], 3, 'Cables on the sea floor carry most of it.'),
        q('Which statement about the web is true?', ['It is the whole internet', 'It uses the internet', 'It needs no computers', 'It is a single cable'], 1, 'The web is one service on the internet.')
      ],
      cards: [
        c('Network', 'Devices connected so they can share data'),
        c('Packet', 'A small piece of data with an address'),
        c('Router', 'A device that directs packets between networks'),
        c('Server', 'A computer that answers requests'),
        c('IP address', 'A number used to direct data to a device'),
        c('DNS', 'The system that matches names to IP addresses')
      ],
      plan: [
        'Learn the words network, packet, router and server.',
        'Draw the path from your device to a website.',
        'Act out sending a message in numbered pieces.',
        'Explain the difference between the web and the internet.',
        'Test yourself with the flash cards.'
      ],
      ideas: [
        'Play a packet game by passing numbered notes.',
        'Draw a map of the devices at home.',
        'Make a comic about the journey of a photo.',
        'Write a simple guide for a new internet user.',
        'Find a public map of undersea cables.',
        'Make a glossary of ten network words.'
      ],
      example: 'When you open a web page, your device asks a server and the page comes back in packets.',
      mistakes: [
        'Some people think the internet and the web are the same thing, but the web runs on the internet.',
        'Some people think most data travels by satellite, but most international data uses cables.'
      ]
    },
    {
      id: 'online-safety',
      name: 'staying safe online',
      also: ['online safety', 'staying safe online', 'stay safe online', 'internet safety', 'e safety', 'esafety', 'e-safety', 'safe online', 'passwords', 'password', 'pasword'],
      means: 'Staying safe online means using the internet in a way that protects you and others.',
      easy: [
        'Keep your passwords private.',
        'Three random words can make a strong password.',
        'Keep personal details like your address to yourself.',
        'People online may not be who they say they are.',
        'Stop and think before you click a link.',
        'Tell a trusted adult if something online worries you.',
        'You can block and report people who upset you.',
        'Be kind, and ask before sharing photos of others.'
      ],
      teen: [
        'A different password for each important account stops one leak from opening the others.',
        'Joining three random words gives a long password that is strong and easier to remember.',
        'Details such as your address, school or location are best kept off public posts.',
        'Online profiles can be faked, so be careful with requests from people you only know online.',
        'Scam messages often rush you, so check carefully before opening links or attachments.',
        'Talking to a trusted adult early can stop an online problem from growing.',
        'Most apps let you block and report users, and saving evidence first can help.',
        'Asking before you share someone\'s photo respects their privacy and their choices.'
      ],
      map: [
        b('Accounts', ['Strong password', 'Two step check', 'Log out']),
        b('Privacy', ['Check settings', 'Guard details', 'Think first']),
        b('Scams', ['Odd links', 'Too good offers', 'Urgent demands']),
        b('Get help', ['Trusted adult', 'Block', 'Report'])
      ],
      quiz: [
        q('Which makes the strongest password?', ['Your pet\'s name', 'Your birth date', 'Three random words', 'The word password'], 2, 'Random words are long and hard to guess.'),
        q('A message says you have won a prize. What should you do?', ['Do not click, and ask', 'Send your address', 'Reply with a password', 'Forward it to friends'], 0, 'Surprise prizes are a common scam.'),
        q('What should you do if something online upsets you?', ['Keep it secret', 'Argue for hours', 'Share it widely', 'Tell a trusted adult'], 3, 'A trusted adult can help you.'),
        q('What does two step verification add?', ['A second screen', 'A second check', 'A second battery', 'A second name'], 1, 'It asks for extra proof when you sign in.'),
        q('Before sharing a photo of a friend, what should you do?', ['Edit it for fun', 'Add their name', 'Ask them first', 'Post it quickly'], 2, 'Your friend should have a say.')
      ],
      cards: [
        c('Strong password', 'Long, hard to guess and not reused'),
        c('Two step verification', 'A second check when you sign in'),
        c('Phishing', 'A trick message that tries to steal details'),
        c('Privacy settings', 'Controls for who can see your things'),
        c('Block', 'Stop someone from contacting you'),
        c('Report', 'Tell the service or an adult about a problem')
      ],
      plan: [
        'Check the privacy settings on one app with an adult.',
        'Make your important passwords long and different.',
        'Turn on two step verification where you can.',
        'Practise spotting the signs of a scam message.',
        'Decide which trusted adult you would go to.'
      ],
      ideas: [
        'Make a poster of three good online habits.',
        'Write a short play about spotting a scam.',
        'Create a family agreement about screens and sharing.',
        'Design a badge for kind online behaviour.',
        'Make a checklist to use before posting.',
        'Run a quiz for younger pupils about safe choices.'
      ],
      example: 'If a stranger asks which school you go to, do not answer, and tell a trusted adult.',
      mistakes: [
        'Some people think deleting a post removes every copy, but others may have saved it.',
        'Some people think they will get into trouble for asking for help, but telling an adult is the right step.'
      ]
    },
    {
      id: 'book-club',
      name: 'a library book club',
      also: ['book club', 'library book club', 'bookclub', 'reading club', 'reading group', 'book group', 'libary book club', 'library club'],
      means: 'A library book club is a group that meets at a library to talk about books.',
      easy: [
        'A book club is a group that talks about books.',
        'Members often read the same book before meeting.',
        'Libraries lend books, so joining can cost very little.',
        'Everyone can share what they liked or disliked.',
        'Different opinions make the talk more interesting.',
        'A leader can ask questions to get people talking.',
        'Simple ground rules help everyone feel welcome.',
        'Members can help to choose the next book.'
      ],
      teen: [
        'A book club brings readers together to discuss what they have read.',
        'Reading the same title before a meeting gives everyone something shared to talk about.',
        'A library may be able to lend several copies of a title or suggest digital versions.',
        'Good discussion covers characters, themes and choices, not only whether people enjoyed the story.',
        'Readers can understand a book differently, and supporting a view with examples helps the group.',
        'A facilitator can prepare open questions that cannot be answered with just yes or no.',
        'Agreed rules, such as listening without interrupting, help quieter members to join in.',
        'Letting members vote on future titles helps the club suit the people in it.'
      ],
      map: [
        b('Planning', ['Meeting time', 'Quiet space', 'Poster']),
        b('Books', ['Mix of styles', 'Enough copies', 'Member votes']),
        b('Meetings', ['Welcome', 'Open questions', 'Next choice']),
        b('Ground rules', ['Listen', 'Be kind', 'No spoilers'])
      ],
      quiz: [
        q('What do book club members mainly do?', ['Repair books', 'Discuss reading', 'Sell magazines', 'Print pages'], 1, 'The club is for talking about books.'),
        q('Which is an open question?', ['Why did she leave?', 'Did she leave?', 'Is it long?', 'Is it blue?'], 0, 'It invites a fuller answer.'),
        q('What helps quieter members join in?', ['Talking over others', 'Very fast turns', 'Listening with care', 'Long speeches'], 2, 'People speak more when they are heard.'),
        q('Where could a club find copies of its book?', ['A bakery', 'A garage', 'A bank', 'A library'], 3, 'Libraries lend books.'),
        q('What is a spoiler?', ['A torn book page', 'A reveal of the plot', 'A late library fine', 'A type of bookmark'], 1, 'It tells people what happens before they read it.')
      ],
      cards: [
        c('Facilitator', 'A person who helps the discussion along'),
        c('Theme', 'A main idea in a book'),
        c('Character', 'A person or creature in a story'),
        c('Genre', 'A type of book, such as mystery'),
        c('Open question', 'A question that invites a longer answer'),
        c('Spoiler', 'News of what happens before someone has read it')
      ],
      plan: [
        'Choose a meeting day, time and quiet space.',
        'Ask the librarian which books have enough copies.',
        'Make a poster to invite members.',
        'Prepare five open questions about the book.',
        'Agree the ground rules at the first meeting.'
      ],
      ideas: [
        'Vote for the next book from a short list.',
        'Invite members to bring a favourite line.',
        'Try a month of mystery stories.',
        'Design a new cover for the book.',
        'Hold a short debate about a character\'s choice.',
        'Make a wall of short reader reviews.'
      ],
      example: 'A club might meet on the first Tuesday of the month and talk for 45 minutes.',
      mistakes: [
        'Some people think they must finish every book to attend, but many clubs welcome them anyway.',
        'Some people think there is one right opinion, but readers can fairly disagree.'
      ]
    },
    {
      id: 'farm-trip',
      name: 'a school trip to a farm',
      also: ['school trip to a farm', 'farm trip', 'farm visit', 'school farm trip', 'trip to a farm', 'visit to a farm', 'school trip', 'farm vist'],
      means: 'A school trip to a farm is a class visit to learn how a farm works.',
      easy: [
        'A farm visit shows where some of our food comes from.',
        'Wash your hands with soap and water after touching animals.',
        'Hand gel does not replace washing your hands on a farm.',
        'Eat only in clean areas, after washing your hands.',
        'Sturdy shoes are useful because farms can be muddy.',
        'Stay with your group and follow the farm rules.',
        'Speak quietly and move calmly near animals.',
        'Tell an adult about any allergies before the trip.'
      ],
      teen: [
        'A farm visit lets students see how crops are grown and animals are cared for.',
        'Washing hands well with soap and running water after touching animals lowers the risk of infection.',
        'Hand gels and wipes are not a substitute for soap and water, as they miss some farm germs.',
        'Food and drink should be kept for clean areas away from animals, after hands are washed.',
        'Sturdy footwear and weather suitable clothes help visitors stay comfortable and safe outdoors.',
        'Farms have machinery and animals, so staying with the group and following instructions matters.',
        'Calm movements and quiet voices are less likely to startle animals.',
        'Organisers need to know about allergies, medicines and access needs before the day.'
      ],
      map: [
        b('Before', ['Consent form', 'Allergy check', 'Risk plan']),
        b('Bring', ['Sturdy shoes', 'Coat', 'Packed lunch']),
        b('On the day', ['Stay in groups', 'Follow rules', 'Wash hands']),
        b('Learning', ['Crops', 'Animals', 'Food journey'])
      ],
      quiz: [
        q('What should you do after touching a farm animal?', ['Use a tissue', 'Wash with soap', 'Wave them dry', 'Use gel only'], 1, 'Soap and running water are needed.'),
        q('Which footwear suits a farm visit?', ['Sturdy shoes', 'Open sandals', 'Soft slippers', 'High heels'], 0, 'Sturdy shoes cope with mud and uneven ground.'),
        q('Where should you eat your lunch?', ['Beside the pens', 'In the barn straw', 'In a clean area', 'While petting'], 2, 'Eating away from animals avoids germs.'),
        q('How should you behave near animals?', ['Shout and clap', 'Run around them', 'Chase them', 'Stay calm'], 3, 'Calm behaviour avoids frightening them.'),
        q('When should the school learn about allergies?', ['After going home', 'Before the trip', 'Next term', 'At the gate only'], 1, 'Early notice lets adults plan.')
      ],
      cards: [
        c('Crop', 'A plant grown for food or other use'),
        c('Livestock', 'Animals kept on a farm'),
        c('Harvest', 'Gathering in a ripe crop'),
        c('Dairy farm', 'A farm that produces milk'),
        c('Consent form', 'A form where a parent agrees to the visit'),
        c('Hygiene', 'Keeping clean to stay healthy')
      ],
      plan: [
        'Read the trip letter and return the consent form.',
        'Write three questions to ask the farmer.',
        'Pack sturdy shoes, a coat and lunch.',
        'Go over the hand washing and safety rules.',
        'After the visit, write down what you learned.'
      ],
      ideas: [
        'Make a spotting sheet of things to find.',
        'Sketch one crop or animal on the visit.',
        'Trace the journey of milk from farm to shop.',
        'Record farm sounds if the farmer agrees.',
        'Write thank you cards to the farm team.',
        'Make a class display of the day.'
      ],
      example: 'A class might see cows being fed, plant seeds and wash their hands before lunch.',
      mistakes: [
        'Some people think hand gel is enough after stroking animals, but soap and water are needed.',
        'Some people think all farms do the same work, but farms grow and raise different things.'
      ]
    },
{
  "id": "ai",
  "name": "artificial intelligence",
  "also": [
    "ai",
    "a i",
    "artificial inteligence",
    "artifical intelligence",
    "machine intelligence",
    "generative ai",
    "chatbots",
    "chatbot"
  ],
  "means": "Artificial intelligence, or AI, is software that does jobs which normally need human thinking.",
  "easy": [
    "AI is software that does jobs that normally need a person to think.",
    "Some AI follows rules that people wrote.",
    "Some AI learns from lots of examples.",
    "Generative AI can make new text, pictures and sound.",
    "A chatbot is a program that you can talk to by typing.",
    "AI can make mistakes, so check what it tells you.",
    "AI does not have feelings like you do.",
    "People choose what an AI is used for."
  ],
  "teen": [
    "AI is software that does tasks which normally need human thinking, such as understanding language.",
    "Rule-based AI follows instructions that people wrote, so its answers are easy to predict.",
    "Data-driven AI finds patterns in many examples, which are called training data.",
    "Generative AI uses patterns from its training data to make new text, pictures, sound or code.",
    "A chatbot answers typed messages, and many modern chatbots use generative AI.",
    "Generative AI can state false things with confidence, so important answers need checking.",
    "AI has no feelings, even when its words sound kind or sad.",
    "People decide how an AI is built and used, so people are responsible for the results."
  ],
  "map": [
    {
      "t": "Types",
      "items": [
        "Rule-based",
        "Data-driven",
        "Generative"
      ]
    },
    {
      "t": "Uses",
      "items": [
        "Translation",
        "Spam filters",
        "Making pictures"
      ]
    },
    {
      "t": "Good points",
      "items": [
        "Works fast",
        "Finds patterns",
        "Helps with ideas"
      ]
    },
    {
      "t": "Problems",
      "items": [
        "Makes mistakes",
        "Can be unfair",
        "Privacy risks"
      ]
    }
  ],
  "quiz": [
    {
      "q": "What does rule-based AI follow?",
      "options": [
        "Its own feelings",
        "Rules written by people",
        "Random numbers",
        "The newest website"
      ],
      "answer": 1,
      "why": "People write the rules, and the program follows them."
    },
    {
      "q": "What is training data?",
      "options": [
        "The examples an AI learns from",
        "A list of its users",
        "The price of an AI",
        "A fitness plan for robots"
      ],
      "answer": 0,
      "why": "Data-driven AI finds patterns in its training data."
    },
    {
      "q": "What can generative AI do?",
      "options": [
        "Feel happy or sad",
        "Always tell the truth",
        "Work with no computer",
        "Make new text or pictures"
      ],
      "answer": 3,
      "why": "Generative AI makes new content from patterns it has learned."
    },
    {
      "q": "Why should you check an answer from an AI?",
      "options": [
        "It is always too short",
        "It hides the answer",
        "It can be wrong",
        "It only knows numbers"
      ],
      "answer": 2,
      "why": "An AI can sound sure and still be wrong."
    },
    {
      "q": "Who is responsible for how an AI is used?",
      "options": [
        "The AI",
        "People",
        "Nobody",
        "The keyboard"
      ],
      "answer": 1,
      "why": "People build it, choose it and use it."
    }
  ],
  "cards": [
    {
      "front": "AI",
      "back": "Software that does jobs which normally need human thinking"
    },
    {
      "front": "Rule-based AI",
      "back": "Follows rules that people wrote"
    },
    {
      "front": "Data-driven AI",
      "back": "Learns patterns from examples"
    },
    {
      "front": "Generative AI",
      "back": "Makes new text, pictures, sound or code"
    },
    {
      "front": "Training data",
      "back": "The examples an AI learns from"
    },
    {
      "front": "Chatbot",
      "back": "A program that answers your messages"
    }
  ],
  "plan": [
    "Write down where you meet AI in one day.",
    "Learn the difference between rules and examples.",
    "Try a clear prompt and a vague prompt, and compare.",
    "Check one AI answer in two other places.",
    "Explain AI to a friend in your own words."
  ],
  "ideas": [
    "Keep an AI diary for one day.",
    "Make a poster called Check Before You Trust.",
    "Write rules for a very simple chatbot.",
    "Hold a class debate about AI and homework.",
    "Compare a story by a person with a story by an AI.",
    "Interview an adult about AI at their work."
  ],
  "example": "A spam filter is AI that learns to spot unwanted email from many examples.",
  "mistakes": [
    "Some people think AI is always right, but it can sound sure and be wrong.",
    "Some people think every robot has AI, but many robots only repeat fixed movements."
  ]
}
  ];
}));
