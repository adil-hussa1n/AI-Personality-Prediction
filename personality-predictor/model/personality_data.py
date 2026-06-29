"""
personality_data.py
====================
Complete MBTI Personality Knowledge Base.

This module contains rich, structured data for all 16 MBTI personality types
including descriptions, strengths, weaknesses, careers, communication styles,
learning styles, leadership styles, famous people, books, and growth suggestions.

This data is used by the prediction API to enrich the raw ML prediction with
human-readable, actionable personality insights.

DISCLAIMER: This is for educational/entertainment purposes only and is NOT
a scientifically validated psychological assessment.
"""

from typing import Dict, List, Any

# ── Type metadata ─────────────────────────────────────────
PERSONALITY_DATA: Dict[str, Dict[str, Any]] = {
    "INTJ": {
        "name"        : "The Architect",
        "tagline"     : "Imaginative and strategic thinkers with a plan for everything.",
        "description" : (
            "INTJs are analytical problem-solvers who relentlessly pursue their vision. "
            "They are highly independent, confident in their ideas, and driven to achieve "
            "ambitious long-term goals. They see the world as a chess board — always "
            "thinking several moves ahead. Often misunderstood as cold, they deeply care "
            "about excellence and competence."
        ),
        "strengths": [
            "Strategic long-term thinking",
            "Highly independent and self-sufficient",
            "Relentless drive for improvement",
            "Confident and decisive",
            "Highly analytical and logical",
            "Determined and goal-oriented",
        ],
        "weaknesses": [
            "Can appear arrogant or dismissive",
            "Overly critical of themselves and others",
            "Struggles with emotional expression",
            "May ignore social niceties",
            "Can be inflexible about their ideas",
            "Tends toward perfectionism",
        ],
        "careers": [
            "Software Architect", "Data Scientist", "Strategy Consultant",
            "Research Scientist", "Judge", "Investment Banker",
            "Military Officer", "Surgeon", "University Professor",
        ],
        "communication_style": (
            "Direct, precise, and intellectually focused. INTJs prefer substantive "
            "conversations over small talk. They communicate with confidence and may "
            "seem blunt — they value accuracy over social comfort."
        ),
        "learning_style": (
            "INTJs are independent learners who prefer to understand systems deeply "
            "rather than memorizing facts. They excel with conceptual frameworks, "
            "enjoy reading, and prefer learning at their own pace."
        ),
        "leadership_style": (
            "Strategic and visionary. INTJs lead by setting clear long-term goals and "
            "high standards. They delegate effectively and expect competence from their "
            "team. They are decisive and not easily swayed by popular opinion."
        ),
        "famous_people": [
            "Elon Musk", "Friedrich Nietzsche", "Christopher Nolan",
            "Hillary Clinton", "Mark Zuckerberg", "Nikola Tesla",
        ],
        "suggested_books": [
            {"title": "The Art of War", "author": "Sun Tzu"},
            {"title": "Thinking, Fast and Slow", "author": "Daniel Kahneman"},
            {"title": "Deep Work", "author": "Cal Newport"},
            {"title": "Zero to One", "author": "Peter Thiel"},
        ],
        "growth_suggestions": [
            "Practice active listening and consider others' perspectives more openly.",
            "Allow yourself to be vulnerable — sharing feelings builds deeper connections.",
            "Celebrate small wins, not just monumental achievements.",
            "Recognize that not every problem has a perfect solution.",
            "Invest in relationships even when they seem inefficient.",
        ],
        "color": "#6C63FF",
        "emoji": "🏛️",
    },

    "INTP": {
        "name"        : "The Logician",
        "tagline"     : "Innovative inventors with an unquenchable thirst for knowledge.",
        "description" : (
            "INTPs are intellectual explorers who love theories, abstract concepts, and "
            "understanding how everything works at a fundamental level. They are the "
            "quintessential thinkers — creative, analytical, and endlessly curious. "
            "They prefer intellectual discussions to social chit-chat and can spend hours "
            "lost in thought. They question everything, including their own beliefs."
        ),
        "strengths": [
            "Exceptional analytical ability",
            "Creative and original thinker",
            "Open-minded and objective",
            "Deep curiosity and love of learning",
            "Strong ability to spot logical inconsistencies",
            "Highly adaptable in intellectual pursuits",
        ],
        "weaknesses": [
            "Struggles with implementation and follow-through",
            "Can be socially withdrawn or awkward",
            "Prone to overthinking and analysis paralysis",
            "May appear condescending unintentionally",
            "Struggles with routine and structure",
            "Indecisive when values conflict",
        ],
        "careers": [
            "Mathematician", "Philosopher", "Software Engineer",
            "Research Scientist", "Economist", "Forensic Analyst",
            "University Professor", "Game Designer", "Architect",
        ],
        "communication_style": (
            "Precise, theoretical, and exploratory. INTPs enjoy intellectual debate "
            "and will challenge ideas rigorously. They dislike emotional reasoning "
            "and prefer ideas to be defended with logic and evidence."
        ),
        "learning_style": (
            "INTPs learn through exploration and questioning. They dislike rote "
            "memorization and thrive when understanding the underlying principles. "
            "They prefer self-directed learning and can hyper-focus on topics of interest."
        ),
        "leadership_style": (
            "INTPs are reluctant leaders who step up when their expertise is clearly "
            "needed. They lead through ideas and vision, giving team members autonomy. "
            "They may struggle with administrative tasks and office politics."
        ),
        "famous_people": [
            "Albert Einstein", "Isaac Newton", "Bill Gates",
            "Charles Darwin", "Blaise Pascal", "Abraham Lincoln",
        ],
        "suggested_books": [
            {"title": "Gödel, Escher, Bach", "author": "Douglas Hofstadter"},
            {"title": "A Brief History of Time", "author": "Stephen Hawking"},
            {"title": "The Structure of Scientific Revolutions", "author": "Thomas Kuhn"},
            {"title": "Superintelligence", "author": "Nick Bostrom"},
        ],
        "growth_suggestions": [
            "Set clear deadlines to overcome analysis paralysis and ship ideas.",
            "Practice social engagement — it gets easier with intentional effort.",
            "Embrace 'good enough' solutions instead of waiting for perfection.",
            "Develop emotional intelligence to connect better with others.",
            "Break large projects into small, actionable steps.",
        ],
        "color": "#00BCD4",
        "emoji": "🔬",
    },

    "ENTJ": {
        "name"        : "The Commander",
        "tagline"     : "Bold, imaginative leaders who always find a way.",
        "description" : (
            "ENTJs are natural-born leaders who combine logical thinking with a drive "
            "to achieve ambitious goals. They are strategic, assertive, and excellent at "
            "organizing people and resources. They are energized by challenges and see "
            "obstacles as opportunities to demonstrate their competence. ENTJs are direct, "
            "efficient, and always focused on the big picture."
        ),
        "strengths": [
            "Natural leadership and command",
            "Strategic long-term planning",
            "Highly decisive and confident",
            "Excellent at organizing people",
            "Energized by challenges",
            "Ambitious and goal-driven",
        ],
        "weaknesses": [
            "Can be domineering or intimidating",
            "Impatient with slower processes",
            "Struggles to acknowledge emotions",
            "May be perceived as ruthless",
            "Can overlook individual needs",
            "Difficulty relaxing or slowing down",
        ],
        "careers": [
            "CEO", "Executive Director", "Entrepreneur",
            "Management Consultant", "Lawyer", "Judge",
            "Investment Banker", "Military General", "Policy Maker",
        ],
        "communication_style": (
            "Direct, assertive, and results-oriented. ENTJs speak with authority "
            "and expect the same level of directness in return. They can handle "
            "criticism well but may be too blunt for sensitive colleagues."
        ),
        "learning_style": (
            "ENTJs learn best through structured environments with clear goals. "
            "They enjoy debate and challenging ideas. They are efficient learners "
            "who quickly extract actionable insights from information."
        ),
        "leadership_style": (
            "Commanding and strategic. ENTJs set high standards, hold people accountable, "
            "and are not afraid to make unpopular decisions. They inspire through "
            "confidence and vision rather than emotional connection."
        ),
        "famous_people": [
            "Steve Jobs", "Napoleon Bonaparte", "Franklin D. Roosevelt",
            "Margaret Thatcher", "Indra Nooyi", "Gordon Ramsay",
        ],
        "suggested_books": [
            {"title": "Good to Great", "author": "Jim Collins"},
            {"title": "The 48 Laws of Power", "author": "Robert Greene"},
            {"title": "Principles", "author": "Ray Dalio"},
            {"title": "The Lean Startup", "author": "Eric Ries"},
        ],
        "growth_suggestions": [
            "Practice empathy — understanding emotions makes you a better leader.",
            "Learn to listen fully before responding.",
            "Allow others to lead occasionally and develop their skills.",
            "Slow down and appreciate the journey, not just the destination.",
            "Be conscious of your impact on sensitive team members.",
        ],
        "color": "#FF5722",
        "emoji": "⚡",
    },

    "ENTP": {
        "name"        : "The Debater",
        "tagline"     : "Smart, curious thinkers who love a good intellectual challenge.",
        "description" : (
            "ENTPs are energetic, quick-witted intellectuals who love generating new "
            "ideas and challenging the status quo. They are excellent at seeing multiple "
            "sides of an argument and enjoy lively debates. ENTPs are visionary thinkers "
            "who struggle with follow-through — they love starting things but lose interest "
            "once the creative challenge is solved. They are charismatic and inspiring."
        ),
        "strengths": [
            "Brilliant at generating creative ideas",
            "Charismatic and persuasive",
            "Excellent at seeing connections",
            "Adaptable and quick-thinking",
            "Energetic and enthusiastic",
            "Great at strategic brainstorming",
        ],
        "weaknesses": [
            "Poor follow-through on ideas",
            "Can be argumentative for sport",
            "May neglect routine responsibilities",
            "Can be insensitive to feelings",
            "Easily bored by routine",
            "Scattered focus across too many projects",
        ],
        "careers": [
            "Entrepreneur", "Lawyer", "Creative Director",
            "Product Manager", "Venture Capitalist", "Political Analyst",
            "Marketing Strategist", "Comedian", "Innovation Consultant",
        ],
        "communication_style": (
            "Witty, energetic, and idea-driven. ENTPs love exploring both sides of any "
            "argument and can be provocative. They communicate rapidly and expect others "
            "to keep up intellectually. They enjoy challenging and being challenged."
        ),
        "learning_style": (
            "ENTPs learn best through debate, exploration, and challenging existing ideas. "
            "They hate rote learning and thrive in environments that reward creative thinking. "
            "They need intellectual stimulation to stay engaged."
        ),
        "leadership_style": (
            "ENTPs lead through inspiration and big ideas. They are excellent at getting "
            "people excited about a vision but may struggle with detailed execution. "
            "They encourage autonomy and enjoy building teams of smart people."
        ),
        "famous_people": [
            "Thomas Edison", "Benjamin Franklin", "Walt Disney",
            "Socrates", "Sacha Baron Cohen", "Tom Hanks",
        ],
        "suggested_books": [
            {"title": "Lateral Thinking", "author": "Edward de Bono"},
            {"title": "The Innovator's Dilemma", "author": "Clayton Christensen"},
            {"title": "Thinking in Systems", "author": "Donella Meadows"},
            {"title": "Outliers", "author": "Malcolm Gladwell"},
        ],
        "growth_suggestions": [
            "Follow through on at least one big idea from start to finish.",
            "Practice deep listening instead of always looking for the next debate.",
            "Develop routines to maintain consistency.",
            "Be sensitive to how your arguments affect others emotionally.",
            "Focus — pick fewer projects and go deeper on each.",
        ],
        "color": "#FF9800",
        "emoji": "💡",
    },

    "INFJ": {
        "name"        : "The Advocate",
        "tagline"     : "Quiet visionaries who inspire others with their idealism.",
        "description" : (
            "INFJs are the rarest MBTI type — quiet, principled, and deeply visionary. "
            "They are driven by an unwavering sense of purpose and a deep care for others. "
            "INFJs have a rare combination of empathy and strategic thinking. They can "
            "sense what others are feeling and use that intuition to connect deeply. "
            "They are idealistic but also practical, and will work tirelessly for a cause "
            "they believe in."
        ),
        "strengths": [
            "Deep empathy and emotional intelligence",
            "Strong personal values and integrity",
            "Visionary and insightful",
            "Excellent listener and counselor",
            "Determined when committed to a cause",
            "Rare ability to inspire and lead quietly",
        ],
        "weaknesses": [
            "Prone to burnout from overextension",
            "Difficulty with criticism",
            "Can be overly idealistic",
            "Private and hard to get to know",
            "Avoids confrontation",
            "May struggle to let go of bad situations",
        ],
        "careers": [
            "Psychologist", "Counselor", "Social Worker",
            "Writer", "Non-profit Director", "Teacher",
            "UX Researcher", "Human Rights Activist", "Therapist",
        ],
        "communication_style": (
            "Thoughtful, empathetic, and purposeful. INFJs choose their words carefully "
            "and prefer meaningful conversations. They are excellent at reading between "
            "the lines and often understand what is unsaid. They dislike superficial talk."
        ),
        "learning_style": (
            "INFJs learn best when material connects to their personal values or bigger "
            "purpose. They prefer conceptual learning over rote memorization and enjoy "
            "both independent study and meaningful discussion groups."
        ),
        "leadership_style": (
            "INFJs lead with quiet inspiration. They build trust through authenticity "
            "and lead by example. They are excellent at understanding team dynamics and "
            "motivating individuals based on their personal strengths."
        ),
        "famous_people": [
            "Martin Luther King Jr.", "Nelson Mandela", "Mother Teresa",
            "Noam Chomsky", "Plato", "J.K. Rowling",
        ],
        "suggested_books": [
            {"title": "Man's Search for Meaning", "author": "Viktor Frankl"},
            {"title": "The Prophet", "author": "Khalil Gibran"},
            {"title": "Quiet: The Power of Introverts", "author": "Susan Cain"},
            {"title": "Boundaries", "author": "Henry Cloud & John Townsend"},
        ],
        "growth_suggestions": [
            "Set firm boundaries to protect your energy from draining relationships.",
            "Share your vision with others — your insights are valuable.",
            "Practice self-compassion and lower your impossibly high standards.",
            "Embrace conflict as an opportunity for growth and clarity.",
            "Allow yourself to receive help and support from others.",
        ],
        "color": "#9C27B0",
        "emoji": "🌿",
    },

    "INFP": {
        "name"        : "The Mediator",
        "tagline"     : "Poetic, kind souls driven by deep personal values.",
        "description" : (
            "INFPs are imaginative idealists guided by their deep personal values and "
            "a powerful inner world. They are empathetic and caring, always looking to "
            "understand people and find meaning in life. INFPs are natural storytellers "
            "who express themselves through creative outlets. They have a quiet fire — "
            "gentle on the surface but intensely passionate about what they believe in."
        ),
        "strengths": [
            "Deeply empathetic and compassionate",
            "Creative and imaginative",
            "Strong personal values",
            "Open-minded and adaptable",
            "Excellent listener and supporter",
            "Passionate about meaningful causes",
        ],
        "weaknesses": [
            "Overly idealistic and impractical",
            "Emotionally vulnerable to criticism",
            "Struggles with self-criticism",
            "Tendency to isolate under stress",
            "Difficulty with direct confrontation",
            "May leave projects unfinished",
        ],
        "careers": [
            "Writer", "Artist", "Counselor",
            "Social Worker", "Teacher", "Musician",
            "UX Designer", "Therapist", "Non-profit Worker",
        ],
        "communication_style": (
            "Warm, personal, and values-driven. INFPs communicate authentically and are "
            "deeply sensitive to tone. They avoid conflict and prefer harmony in conversations. "
            "They express themselves beautifully through writing and creative forms."
        ),
        "learning_style": (
            "INFPs thrive when learning is connected to personal meaning. They love "
            "independent exploration, creative projects, and material that challenges "
            "them to reflect on deeper truths. They dislike rigid, impersonal systems."
        ),
        "leadership_style": (
            "INFPs lead with heart and vision. They inspire through authenticity and "
            "create inclusive environments where everyone's voice is valued. They prefer "
            "collaborative leadership and may struggle with tough decisions."
        ),
        "famous_people": [
            "William Shakespeare", "J.R.R. Tolkien", "John Lennon",
            "Virginia Woolf", "Princess Diana", "Albert Camus",
        ],
        "suggested_books": [
            {"title": "The Alchemist", "author": "Paulo Coelho"},
            {"title": "Big Magic", "author": "Elizabeth Gilbert"},
            {"title": "The Artist's Way", "author": "Julia Cameron"},
            {"title": "Daring Greatly", "author": "Brené Brown"},
        ],
        "growth_suggestions": [
            "Build resilience by learning to separate your identity from criticism.",
            "Create structure around your creative projects to see them to completion.",
            "Practice setting limits with people who take advantage of your kindness.",
            "Learn to share your ideas more openly — the world needs your perspective.",
            "Embrace action: done is better than perfect.",
        ],
        "color": "#4CAF50",
        "emoji": "🌸",
    },

    "ENFJ": {
        "name"        : "The Protagonist",
        "tagline"     : "Charismatic leaders who bring out the best in people.",
        "description" : (
            "ENFJs are warm, empathetic leaders who are naturally drawn to helping others "
            "grow and succeed. They have a gift for seeing the potential in everyone and "
            "inspiring them to reach it. ENFJs are deeply committed to their values and "
            "community. They are charismatic communicators who build strong relationships "
            "and create harmonious, collaborative environments wherever they go."
        ),
        "strengths": [
            "Natural charisma and leadership",
            "Deep empathy and emotional intelligence",
            "Excellent communicator and motivator",
            "Highly organized and proactive",
            "Strong ethical compass",
            "Brings out the best in others",
        ],
        "weaknesses": [
            "Overly idealistic about people",
            "Can lose sight of own needs",
            "Difficulty with criticism",
            "Can be preachy about values",
            "Struggles to make unpopular decisions",
            "May manipulate inadvertently",
        ],
        "careers": [
            "Teacher", "Life Coach", "HR Director",
            "Non-profit Director", "Politician", "Psychologist",
            "Marketing Manager", "Religious Leader", "TV Host",
        ],
        "communication_style": (
            "Warm, encouraging, and people-centered. ENFJs are naturally persuasive "
            "and know how to connect with anyone. They are excellent at delivering "
            "difficult feedback with empathy and always consider the emotional impact "
            "of their words."
        ),
        "learning_style": (
            "ENFJs learn best in collaborative, discussion-based environments. They "
            "enjoy learning alongside others and applying knowledge to help people. "
            "They are excellent at explaining concepts to others, which reinforces their "
            "own learning."
        ),
        "leadership_style": (
            "ENFJs are transformational leaders who inspire through vision and genuine "
            "care. They invest deeply in their team's development and create highly "
            "loyal, motivated teams. They lead with both heart and strategy."
        ),
        "famous_people": [
            "Barack Obama", "Oprah Winfrey", "Nelson Mandela",
            "Maya Angelou", "Martin Luther King Jr.", "Jennifer Lawrence",
        ],
        "suggested_books": [
            {"title": "Dare to Lead", "author": "Brené Brown"},
            {"title": "The 7 Habits of Highly Effective People", "author": "Stephen Covey"},
            {"title": "How to Win Friends and Influence People", "author": "Dale Carnegie"},
            {"title": "Leaders Eat Last", "author": "Simon Sinek"},
        ],
        "growth_suggestions": [
            "Practice prioritizing your own needs — you can't pour from an empty cup.",
            "Accept that not everyone will respond to your help the way you hope.",
            "Set boundaries with those who take your generosity for granted.",
            "Develop thicker skin for criticism — it's information, not rejection.",
            "Practice sitting with discomfort instead of immediately trying to fix it.",
        ],
        "color": "#E91E63",
        "emoji": "🌟",
    },

    "ENFP": {
        "name"        : "The Campaigner",
        "tagline"     : "Enthusiastic, creative spirits who thrive on human connection.",
        "description" : (
            "ENFPs are free-spirited, enthusiastic explorers who see life as full of "
            "exciting possibilities. They are deeply empathetic, endlessly curious, "
            "and genuinely love people. ENFPs have a remarkable ability to find meaning "
            "and potential in every situation and person. They are charismatic, creative, "
            "and deeply authentic — always seeking a life that aligns with their values."
        ),
        "strengths": [
            "Highly creative and imaginative",
            "Genuine enthusiasm and energy",
            "Deep empathy and people insight",
            "Excellent at inspiring others",
            "Adaptable and open-minded",
            "Excellent communicator",
        ],
        "weaknesses": [
            "Struggles to focus on one thing",
            "Poor follow-through on projects",
            "Highly sensitive to criticism",
            "Can be disorganized",
            "Prone to emotional ups and downs",
            "May overcommit to causes",
        ],
        "careers": [
            "Journalist", "Entrepreneur", "Actor",
            "Counselor", "Marketing Creative", "Activist",
            "Life Coach", "Teacher", "Product Designer",
        ],
        "communication_style": (
            "Warm, enthusiastic, and idea-rich. ENFPs communicate with passion and "
            "authenticity. They are naturally engaging storytellers who make people "
            "feel seen and heard. They dislike rigid, impersonal communication styles."
        ),
        "learning_style": (
            "ENFPs are holistic, curiosity-driven learners who need to feel personal "
            "connection to the material. They love learning through experience, "
            "discussion, and creative exploration. They can hyper-focus when passionate."
        ),
        "leadership_style": (
            "ENFPs lead through inspiration and genuine human connection. They create "
            "inclusive, enthusiastic team cultures and are excellent at recruiting "
            "people to a shared vision. They may need support with detailed planning."
        ),
        "famous_people": [
            "Robin Williams", "Walt Disney", "Mark Twain",
            "Ellen DeGeneres", "Anne Frank", "Drew Barrymore",
        ],
        "suggested_books": [
            {"title": "The Power of Now", "author": "Eckhart Tolle"},
            {"title": "Flow", "author": "Mihaly Csikszentmihalyi"},
            {"title": "The Magic of Thinking Big", "author": "David Schwartz"},
            {"title": "Eat, Pray, Love", "author": "Elizabeth Gilbert"},
        ],
        "growth_suggestions": [
            "Choose ONE passion project and commit to seeing it through.",
            "Build daily routines that support your goals.",
            "Practice grounding techniques to manage emotional overwhelm.",
            "Say no to good opportunities to make room for great ones.",
            "Develop the discipline to match your tremendous creative vision.",
        ],
        "color": "#FF4081",
        "emoji": "🎨",
    },

    "ISTJ": {
        "name"        : "The Logistician",
        "tagline"     : "Practical, fact-minded individuals whose reliability is unmatched.",
        "description" : (
            "ISTJs are responsible, dependable pillars of strength. They are deeply "
            "committed to duty, tradition, and doing things the right way. ISTJs are "
            "methodical, thorough, and consistent in everything they do. They may not "
            "seek the spotlight, but they are the backbone of any organization — always "
            "reliable, always prepared, always following through on their commitments."
        ),
        "strengths": [
            "Exceptionally reliable and dependable",
            "Highly organized and methodical",
            "Strong sense of duty and integrity",
            "Detail-oriented and thorough",
            "Patient and persistent",
            "Calm under pressure",
        ],
        "weaknesses": [
            "Resistant to change and new methods",
            "Can be overly rigid in thinking",
            "Struggles to express emotions",
            "May seem cold or inflexible",
            "Slow to adapt to disruption",
            "Can over-prioritize work over relationships",
        ],
        "careers": [
            "Accountant", "Civil Engineer", "Military Officer",
            "Project Manager", "Judge", "Auditor",
            "Database Administrator", "Financial Analyst", "Surgeon",
        ],
        "communication_style": (
            "Clear, precise, and fact-based. ISTJs communicate directly and expect the "
            "same in return. They prefer written communication for important matters "
            "and back up their points with data and evidence."
        ),
        "learning_style": (
            "ISTJs learn through structured, step-by-step instruction. They excel at "
            "mastering facts and procedures through repetition. They prefer clear "
            "learning objectives and dislike ambiguity in assignments."
        ),
        "leadership_style": (
            "ISTJs lead through structure, consistency, and clear expectations. They "
            "are fair, firm, and lead by example. They create stable, organized "
            "environments and are excellent at managing complex systems."
        ),
        "famous_people": [
            "George Washington", "Angela Merkel", "Jeff Bezos",
            "Natalie Portman", "Warren Buffett", "Condoleezza Rice",
        ],
        "suggested_books": [
            {"title": "Atomic Habits", "author": "James Clear"},
            {"title": "Getting Things Done", "author": "David Allen"},
            {"title": "The Checklist Manifesto", "author": "Atul Gawande"},
            {"title": "Drive", "author": "Daniel H. Pink"},
        ],
        "growth_suggestions": [
            "Practice flexibility — the best path isn't always the established one.",
            "Share your feelings more openly with people you trust.",
            "Embrace change as an opportunity, not a threat.",
            "Take regular breaks — rest is part of peak performance.",
            "Explore new experiences outside your comfort zone.",
        ],
        "color": "#607D8B",
        "emoji": "📋",
    },

    "ISFJ": {
        "name"        : "The Defender",
        "tagline"     : "Dedicated protectors who care deeply for those they love.",
        "description" : (
            "ISFJs are warm-hearted, conscientious caretakers who find deep satisfaction "
            "in serving others. They are highly attuned to the needs of those around them "
            "and go out of their way to make people comfortable. ISFJs have excellent "
            "memories for details about people's lives, remembering the little things that "
            "matter most. They are reliable, patient, and deeply loyal."
        ),
        "strengths": [
            "Deeply caring and supportive",
            "Excellent attention to detail",
            "Highly reliable and trustworthy",
            "Patient and thoughtful",
            "Strong observational skills",
            "Loyal and protective of loved ones",
        ],
        "weaknesses": [
            "Tends to neglect own needs",
            "Difficulty with change",
            "Avoids confrontation",
            "Can become overwhelmed by criticism",
            "Takes on too much responsibility",
            "Reluctant to delegate",
        ],
        "careers": [
            "Nurse", "Teacher", "Social Worker",
            "Librarian", "Interior Designer", "Administrative Manager",
            "Counselor", "Pediatrician", "HR Specialist",
        ],
        "communication_style": (
            "Warm, considerate, and supportive. ISFJs communicate gently and with "
            "genuine concern. They are excellent listeners and prefer harmony to "
            "conflict. They may struggle to share negative feedback but do so with "
            "great care when needed."
        ),
        "learning_style": (
            "ISFJs learn best in structured, supportive environments. They excel at "
            "practical, hands-on learning and thrive with patient, encouraging teachers. "
            "They prefer detailed, step-by-step instruction and dislike abstract theory."
        ),
        "leadership_style": (
            "ISFJs lead through service and example. They create nurturing environments "
            "where every team member feels valued. They are excellent at operational "
            "management but may struggle with asserting authority when needed."
        ),
        "famous_people": [
            "Mother Teresa", "Beyoncé", "Kate Middleton",
            "Halle Berry", "Vin Diesel", "Queen Elizabeth II",
        ],
        "suggested_books": [
            {"title": "The Gifts of Imperfection", "author": "Brené Brown"},
            {"title": "Boundaries", "author": "Henry Cloud & John Townsend"},
            {"title": "When I Say No, I Feel Guilty", "author": "Manuel J. Smith"},
            {"title": "The 5 Love Languages", "author": "Gary Chapman"},
        ],
        "growth_suggestions": [
            "Practice saying no without guilt — your needs matter too.",
            "Speak up when you disagree — your perspective is valuable.",
            "Allow yourself to receive care, not just give it.",
            "Trust others to handle their own problems sometimes.",
            "Challenge yourself to try new approaches and methods.",
        ],
        "color": "#8BC34A",
        "emoji": "🛡️",
    },

    "ESTJ": {
        "name"        : "The Executive",
        "tagline"     : "Excellent administrators who manage things and people.",
        "description" : (
            "ESTJs are natural administrators who excel at managing people and processes. "
            "They believe strongly in order, structure, and tradition. ESTJs are direct, "
            "reliable, and highly organized leaders who get things done. They set high "
            "standards and expect everyone to meet them. They are community-focused and "
            "take their responsibilities very seriously."
        ),
        "strengths": [
            "Highly organized and systematic",
            "Natural leader and manager",
            "Decisive and direct",
            "Reliable and trustworthy",
            "Strong at creating order",
            "Excellent at enforcing standards",
        ],
        "weaknesses": [
            "Can be inflexible with rules",
            "May be judgmental of different lifestyles",
            "Struggles to admit fault",
            "Can prioritize rules over people",
            "May come across as bossy",
            "Resistant to unconventional ideas",
        ],
        "careers": [
            "Business Manager", "Military Officer", "Judge",
            "Financial Officer", "School Principal", "Police Officer",
            "CEO", "Insurance Agent", "Civil Engineer",
        ],
        "communication_style": (
            "Direct, factual, and authoritative. ESTJs communicate with confidence "
            "and clarity. They prefer straightforward communication and dislike "
            "vagueness or unnecessary emotional expression in professional settings."
        ),
        "learning_style": (
            "ESTJs are structured learners who excel in traditional educational "
            "settings. They appreciate clear learning goals, organized material, "
            "and practical application of knowledge. They prefer time-tested methods."
        ),
        "leadership_style": (
            "ESTJs are firm, fair, and highly organized leaders. They create clear "
            "hierarchies and expect accountability from all team members. They lead "
            "with authority and are skilled at managing large operations."
        ),
        "famous_people": [
            "Hillary Clinton", "Michelle Obama", "Sonia Sotomayor",
            "John D. Rockefeller", "Lyndon B. Johnson", "Judge Judy",
        ],
        "suggested_books": [
            {"title": "The Effective Executive", "author": "Peter Drucker"},
            {"title": "Good to Great", "author": "Jim Collins"},
            {"title": "Extreme Ownership", "author": "Jocko Willink"},
            {"title": "The Obstacle Is the Way", "author": "Ryan Holiday"},
        ],
        "growth_suggestions": [
            "Practice considering unconventional solutions before dismissing them.",
            "Develop empathy for team members with different working styles.",
            "Allow yourself to be wrong sometimes — it builds trust.",
            "Explore the 'why' behind rules rather than just enforcing them.",
            "Invest in understanding emotions as a leadership tool.",
        ],
        "color": "#795548",
        "emoji": "⚖️",
    },

    "ESFJ": {
        "name"        : "The Consul",
        "tagline"     : "Caring social butterflies who love being in a helping role.",
        "description" : (
            "ESFJs are warm, social, and highly attuned to the needs of others. "
            "They are natural hosts who create inclusive, caring environments wherever "
            "they go. ESFJs are deeply committed to their social network and take great "
            "joy in being of service to others. They value tradition, harmony, and "
            "belonging. They are incredibly loyal and remember important details about "
            "everyone they care for."
        ),
        "strengths": [
            "Warm and genuinely caring",
            "Highly organized and practical",
            "Excellent social skills",
            "Loyal and dependable friend",
            "Great at creating harmony",
            "Motivated by helping others",
        ],
        "weaknesses": [
            "Overly concerned with social approval",
            "Inflexible with personal values",
            "Vulnerable to criticism",
            "Can be selfless to a fault",
            "Struggles with change",
            "May be too concerned with status",
        ],
        "careers": [
            "School Counselor", "Event Planner", "Nurse",
            "Sales Manager", "PR Manager", "Social Worker",
            "Teacher", "Office Manager", "Hospitality Manager",
        ],
        "communication_style": (
            "Warm, personal, and supportive. ESFJs are excellent communicators who "
            "make others feel comfortable. They are attentive listeners and go out of "
            "their way to validate others. They prefer harmonious interactions and "
            "avoid conflict."
        ),
        "learning_style": (
            "ESFJs learn best in social, supportive environments. They enjoy "
            "collaborative learning, clear instruction, and immediate practical "
            "application. They are motivated by positive reinforcement."
        ),
        "leadership_style": (
            "ESFJs lead through building strong team relationships and creating "
            "inclusive cultures. They are excellent at motivating teams through "
            "recognition and genuine care. They may struggle with assertive decision-making."
        ),
        "famous_people": [
            "Bill Clinton", "Jennifer Lopez", "Taylor Swift",
            "Hugh Jackman", "Elton John", "Whitney Houston",
        ],
        "suggested_books": [
            {"title": "The 5 Love Languages", "author": "Gary Chapman"},
            {"title": "Crucial Conversations", "author": "Kerry Patterson"},
            {"title": "Start with Why", "author": "Simon Sinek"},
            {"title": "Emotional Intelligence", "author": "Daniel Goleman"},
        ],
        "growth_suggestions": [
            "Practice making decisions based on logic, not just social harmony.",
            "Develop thicker skin — not everyone will always approve of you.",
            "Set aside time for self-reflection and personal needs.",
            "Learn to have difficult conversations with kindness and assertiveness.",
            "Trust your own judgment even when it contradicts social expectations.",
        ],
        "color": "#F44336",
        "emoji": "🌻",
    },

    "ISTP": {
        "name"        : "The Virtuoso",
        "tagline"     : "Bold, practical experimenters who love mastering tools and crafts.",
        "description" : (
            "ISTPs are observant, logical artisans who approach life as a hands-on "
            "experiment. They are naturally skilled at understanding how mechanical "
            "systems work and can fix almost anything. ISTPs are calm under pressure, "
            "adaptable, and extremely effective in crises. They prefer action over "
            "endless discussion and learn best by doing."
        ),
        "strengths": [
            "Excellent mechanical aptitude",
            "Calm and rational under pressure",
            "Highly adaptable and resourceful",
            "Independent and self-sufficient",
            "Efficient problem-solver",
            "Excellent observational skills",
        ],
        "weaknesses": [
            "Can be private and hard to read",
            "Struggles with long-term commitment",
            "May seem insensitive to feelings",
            "Can be stubborn about facts",
            "Bored by routine and bureaucracy",
            "Risk-prone behavior",
        ],
        "careers": [
            "Mechanical Engineer", "Software Developer", "Pilot",
            "Surgeon", "Forensic Scientist", "Firefighter",
            "Athlete", "Carpenter", "Military Specialist",
        ],
        "communication_style": (
            "Concise, direct, and action-oriented. ISTPs speak when they have "
            "something important to say. They communicate with facts and prefer "
            "practical demonstrations over lengthy explanations."
        ),
        "learning_style": (
            "ISTPs learn by doing and taking things apart. They excel at "
            "hands-on learning and experimentation. They prefer to discover "
            "how things work through direct experience rather than theory."
        ),
        "leadership_style": (
            "ISTPs lead quietly through expertise and example. They are "
            "effective in crisis situations and give team members significant "
            "autonomy. They prefer to lead from the front rather than managing "
            "from above."
        ),
        "famous_people": [
            "Clint Eastwood", "Buster Keaton", "Michael Jordan",
            "Bruce Lee", "Tom Cruise", "Scarlett Johansson",
        ],
        "suggested_books": [
            {"title": "The Pragmatic Programmer", "author": "Andrew Hunt & David Thomas"},
            {"title": "Shop Class as Soulcraft", "author": "Matthew Crawford"},
            {"title": "Zen and the Art of Motorcycle Maintenance", "author": "Robert Pirsig"},
            {"title": "The Art of Learning", "author": "Josh Waitzkin"},
        ],
        "growth_suggestions": [
            "Practice expressing your thoughts and feelings before they bottle up.",
            "Develop longer-term perspective alongside your in-the-moment strengths.",
            "Build routines that support your biggest goals.",
            "Invest time in your most important relationships.",
            "Learn to consider the emotional impact of your directness on others.",
        ],
        "color": "#009688",
        "emoji": "🔧",
    },

    "ISFP": {
        "name"        : "The Adventurer",
        "tagline"     : "Flexible artists who are always ready to explore new experiences.",
        "description" : (
            "ISFPs are gentle, free-spirited souls who express themselves through "
            "creativity and sensory experience. They live fully in the present moment "
            "and find beauty in the world around them. ISFPs are deeply caring and loyal "
            "to those they love, but prefer to show this through actions rather than "
            "words. They value freedom and dislike rigid structures or constraints."
        ),
        "strengths": [
            "Highly attuned to beauty and aesthetics",
            "Warm, genuine, and empathetic",
            "Excellent at being present",
            "Flexible and open to experience",
            "Loyal and deeply caring",
            "Creative with natural artistic ability",
        ],
        "weaknesses": [
            "Struggles with long-term planning",
            "Avoids conflict intensely",
            "Easily stressed by too much criticism",
            "Difficulty with abstract concepts",
            "Can be unpredictable",
            "May struggle to assert needs",
        ],
        "careers": [
            "Artist", "Musician", "Fashion Designer",
            "Nurse", "Veterinarian", "Physical Therapist",
            "Chef", "Graphic Designer", "Forest Ranger",
        ],
        "communication_style": (
            "Gentle, personal, and authentic. ISFPs communicate through actions more "
            "than words. They are warm but private, and open up only with people they "
            "deeply trust. They avoid abstract debate and prefer tangible, real conversations."
        ),
        "learning_style": (
            "ISFPs are tactile, experiential learners. They absorb information through "
            "doing, creating, and experiencing. They thrive with practical exercises and "
            "artistic expressions of knowledge. Rigid lecture-style learning drains them."
        ),
        "leadership_style": (
            "ISFPs lead quietly through personal example and genuine care. They "
            "inspire loyalty through authenticity. They prefer collaborative, "
            "non-hierarchical environments and struggle with authoritarian structures."
        ),
        "famous_people": [
            "Michael Jackson", "Marilyn Monroe", "Bob Dylan",
            "Jimi Hendrix", "Lady Gaga", "David Bowie",
        ],
        "suggested_books": [
            {"title": "The War of Art", "author": "Steven Pressfield"},
            {"title": "Bird by Bird", "author": "Anne Lamott"},
            {"title": "Steal Like an Artist", "author": "Austin Kleon"},
            {"title": "The Body Keeps the Score", "author": "Bessel van der Kolk"},
        ],
        "growth_suggestions": [
            "Practice advocating for your needs — your voice deserves to be heard.",
            "Build simple routines that give structure to your creative freedom.",
            "Engage with abstract thinking occasionally to broaden your perspective.",
            "Face small conflicts rather than avoiding them — it builds confidence.",
            "Share your art and creativity more openly with the world.",
        ],
        "color": "#00BFA5",
        "emoji": "🎵",
    },

    "ESTP": {
        "name"        : "The Entrepreneur",
        "tagline"     : "Smart, energetic risk-takers who live on the edge.",
        "description" : (
            "ESTPs are energetic, action-oriented thrill-seekers who thrive in the "
            "present moment. They are highly perceptive, naturally charismatic, and "
            "incredibly adaptable. ESTPs are natural salespeople who can read any room "
            "and respond with impressive speed. They prefer action to theory and are "
            "masters of crisis management and improvisation."
        ),
        "strengths": [
            "Bold, direct, and perceptive",
            "Excellent at reading people",
            "Highly adaptable and quick-thinking",
            "Energetic and charismatic",
            "Excellent negotiator",
            "Thrives under pressure",
        ],
        "weaknesses": [
            "Impatient with theory and abstraction",
            "Can be insensitive to feelings",
            "May rush into risky situations",
            "Struggles with long-term commitment",
            "Can be manipulative",
            "Easily bored by routine",
        ],
        "careers": [
            "Entrepreneur", "Stockbroker", "Detective",
            "Athlete", "Sales Director", "Paramedic",
            "Real Estate Agent", "Marketing Director", "Firefighter",
        ],
        "communication_style": (
            "Bold, direct, and high-energy. ESTPs communicate with confidence and "
            "charisma. They are master negotiators and storytellers. They prefer "
            "action-oriented conversations over endless hypotheticals."
        ),
        "learning_style": (
            "ESTPs learn best by doing, experimenting, and getting immediate feedback. "
            "They excel in hands-on environments and struggle with abstract theory. "
            "They are fast learners when personally engaged."
        ),
        "leadership_style": (
            "ESTPs are action-oriented leaders who thrive in crisis. They read people "
            "and situations quickly and adapt their approach accordingly. They are "
            "excellent at motivating teams with energy and directness."
        ),
        "famous_people": [
            "Donald Trump", "Ernest Hemingway", "Jack Nicholson",
            "Madonna", "Eddie Murphy", "Theodore Roosevelt",
        ],
        "suggested_books": [
            {"title": "Never Split the Difference", "author": "Chris Voss"},
            {"title": "The Art of the Deal", "author": "Donald Trump"},
            {"title": "Influence", "author": "Robert Cialdini"},
            {"title": "The Way of the Wolf", "author": "Jordan Belfort"},
        ],
        "growth_suggestions": [
            "Practice slowing down to consider long-term consequences.",
            "Develop emotional intelligence to connect more deeply with others.",
            "Build habits that support sustained focus on important goals.",
            "Consider the feelings of others before acting on impulse.",
            "Learn to find satisfaction in steady progress, not just big wins.",
        ],
        "color": "#FF6F00",
        "emoji": "🚀",
    },

    "ESFP": {
        "name"        : "The Entertainer",
        "tagline"     : "Spontaneous, energetic entertainers who love the spotlight.",
        "description" : (
            "ESFPs are vivacious, enthusiastic performers who love life and the people "
            "in it. They bring joy and energy to every room they enter and have a natural "
            "gift for making people feel included and celebrated. ESFPs are spontaneous "
            "and live fully in the present moment. They are deeply empathetic and "
            "generous with their time, energy, and affection."
        ),
        "strengths": [
            "Naturally entertaining and fun",
            "Highly empathetic and people-centered",
            "Spontaneous and flexible",
            "Excellent at reading the room",
            "Generous and warm-hearted",
            "Brings energy and positivity",
        ],
        "weaknesses": [
            "Avoids serious or difficult topics",
            "Can be easily distracted",
            "Struggles with long-term planning",
            "Highly sensitive to criticism",
            "May prioritize fun over responsibility",
            "Can conflict-avoid excessively",
        ],
        "careers": [
            "Actor", "Musician", "Event Planner",
            "Tour Guide", "Flight Attendant", "Teacher",
            "Sales Representative", "Comedian", "Social Media Influencer",
        ],
        "communication_style": (
            "Enthusiastic, expressive, and people-focused. ESFPs communicate with "
            "energy and humor. They are natural storytellers who make every interaction "
            "feel like a celebration. They are highly attuned to others' emotional states."
        ),
        "learning_style": (
            "ESFPs learn best through experiential, social, and hands-on methods. "
            "They enjoy group activities, demonstrations, and learning through play. "
            "Abstract concepts need to be grounded in real-world application."
        ),
        "leadership_style": (
            "ESFPs lead with enthusiasm and personal connection. They create energetic, "
            "positive team cultures and are excellent at motivating through fun and "
            "recognition. They may struggle with strategic long-term planning."
        ),
        "famous_people": [
            "Marilyn Monroe", "Elvis Presley", "Jamie Oliver",
            "Adele", "Will Smith", "Miley Cyrus",
        ],
        "suggested_books": [
            {"title": "The Power of Habit", "author": "Charles Duhigg"},
            {"title": "You Are a Badass", "author": "Jen Sincero"},
            {"title": "Present over Perfect", "author": "Shauna Niequist"},
            {"title": "The Happiness Advantage", "author": "Shawn Achor"},
        ],
        "growth_suggestions": [
            "Practice sitting with discomfort instead of seeking immediate distraction.",
            "Set specific goals and create accountability structures.",
            "Develop a longer-term perspective for financial and career planning.",
            "Learn to engage with serious topics — they're part of life too.",
            "Channel your people skills into a deeper purpose.",
        ],
        "color": "#FFCA28",
        "emoji": "🎭",
    },
}


def get_personality(mbti_type: str) -> Dict[str, Any]:
    """
    Retrieve personality data for a given MBTI type.
    
    Args:
        mbti_type: Uppercase MBTI string (e.g., 'INTJ')
    Returns:
        Dictionary with full personality data
    Raises:
        KeyError: If type is not recognized
    """
    mbti_type = mbti_type.upper().strip()
    if mbti_type not in PERSONALITY_DATA:
        raise KeyError(f"Unknown MBTI type: {mbti_type}")
    return PERSONALITY_DATA[mbti_type]


def get_all_types() -> List[str]:
    """Return list of all 16 MBTI type codes."""
    return list(PERSONALITY_DATA.keys())
