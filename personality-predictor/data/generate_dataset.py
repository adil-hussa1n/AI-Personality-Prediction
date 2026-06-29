"""
generate_dataset.py
====================
Generates a realistic synthetic MBTI dataset for training.

WHY SYNTHETIC DATA?
  The Kaggle MBTI dataset requires a login. This script creates a 
  structurally identical dataset that works with the same ML pipeline.
  Replace data/raw/mbti_500.csv with the real Kaggle dataset for
  production-quality results.

MBTI TYPES:
  The 16 Myers-Briggs Type Indicators are formed from 4 dichotomies:
  - E/I  (Extraversion / Introversion)
  - N/S  (Intuition / Sensing)
  - T/F  (Thinking / Feeling)
  - J/P  (Judging / Perceiving)

USAGE:
  python data/generate_dataset.py
"""

import random
import csv
import os
from pathlib import Path

# ── Seed for reproducibility ──────────────────────────────
random.seed(42)

# ── Output path ───────────────────────────────────────────
OUTPUT_PATH = Path(__file__).parent / "raw" / "mbti_500.csv"
SAMPLES_PER_TYPE = 150   # 16 types × 150 = 2,400 samples total

# ── All 16 MBTI types ─────────────────────────────────────
MBTI_TYPES = [
    "INTJ", "INTP", "ENTJ", "ENTP",
    "INFJ", "INFP", "ENFJ", "ENFP",
    "ISTJ", "ISFJ", "ESTJ", "ESFJ",
    "ISTP", "ISFP", "ESTP", "ESFP",
]

# ── Type-specific language patterns ───────────────────────
# Each type has characteristic words, phrases, and topics
TYPE_PATTERNS = {
    "INTJ": {
        "words": ["strategy", "efficient", "logical", "system", "plan", "analyze",
                  "optimize", "framework", "theory", "complex", "pattern", "independent",
                  "vision", "long-term", "competent", "intellectual", "rational", "goal"],
        "phrases": [
            "I prefer working independently on complex problems.",
            "My long-term vision guides every decision I make.",
            "I find small talk inefficient and draining.",
            "I enjoy developing strategic frameworks and systems.",
            "Logic and competence are the qualities I value most.",
            "I often see patterns others miss in complex systems.",
            "I prefer depth over breadth in my intellectual pursuits.",
            "I set high standards for myself and others.",
        ]
    },
    "INTP": {
        "words": ["theory", "logic", "curious", "explore", "concept", "abstract",
                  "analyze", "understand", "question", "precise", "idea", "knowledge",
                  "hypothesis", "debate", "intellectual", "wonder", "model", "framework"],
        "phrases": [
            "I love exploring theoretical concepts and thought experiments.",
            "I question everything and seek deep understanding.",
            "I enjoy debating ideas just to understand all perspectives.",
            "My mind constantly generates new theories and models.",
            "I prefer precision and accuracy over social niceties.",
            "I find myself lost in thought more often than not.",
            "Abstract concepts fascinate me more than practical details.",
            "I value intellectual honesty above all else.",
        ]
    },
    "ENTJ": {
        "words": ["lead", "efficient", "goal", "achieve", "organize", "strategic",
                  "decisive", "command", "execute", "results", "ambitious", "direct",
                  "competitive", "power", "success", "vision", "drive", "performance"],
        "phrases": [
            "I naturally take charge and lead teams toward clear goals.",
            "I set ambitious targets and hold people accountable.",
            "Efficiency and results matter more than feelings.",
            "I thrive in competitive environments and high-stakes decisions.",
            "I'm always thinking about how to improve and optimize.",
            "I don't hesitate to make tough decisions when needed.",
            "I enjoy organizing people and resources for maximum impact.",
            "My vision is always set on the long-term strategic picture.",
        ]
    },
    "ENTP": {
        "words": ["debate", "idea", "innovative", "challenge", "creative", "possibility",
                  "argue", "concept", "brainstorm", "curious", "clever", "witty",
                  "explore", "change", "unconventional", "devil", "advocate", "stimulate"],
        "phrases": [
            "I love brainstorming wild ideas and challenging conventions.",
            "I enjoy playing devil's advocate just to explore possibilities.",
            "Every problem is an exciting puzzle to solve creatively.",
            "I get bored when things become too routine or predictable.",
            "I thrive in environments that value innovation and quick thinking.",
            "I love a good intellectual debate and can argue any side.",
            "I'm constantly generating new ideas and connections between concepts.",
            "I find conventional thinking boring and like to question norms.",
        ]
    },
    "INFJ": {
        "words": ["meaning", "empathy", "vision", "insight", "inspire", "connect",
                  "deep", "purpose", "harmony", "understand", "authentic", "idealist",
                  "intuition", "people", "care", "values", "transform", "mission"],
        "phrases": [
            "I deeply care about making a meaningful difference in the world.",
            "I can often sense what others are feeling without them saying a word.",
            "I'm driven by a strong sense of purpose and personal values.",
            "I seek deep, authentic connections rather than surface-level interaction.",
            "I often have strong intuitions about people and situations.",
            "I want to inspire and help people reach their full potential.",
            "I think deeply about the future and work toward a better vision.",
            "I feel drained by conflict and seek harmony in relationships.",
        ]
    },
    "INFP": {
        "words": ["value", "authentic", "creative", "dream", "feeling", "meaning",
                  "identity", "explore", "imagination", "poetry", "art", "idealism",
                  "empathy", "harmony", "personal", "emotion", "unique", "sensitive"],
        "phrases": [
            "I pour my heart into creative expression and personal projects.",
            "My values are the compass that guides every decision I make.",
            "I feel deeply and connect emotionally to everything around me.",
            "I prefer to imagine possibilities rather than accept things as they are.",
            "I need time alone to process my rich inner world.",
            "Authenticity matters more to me than social acceptance.",
            "I love writing, art, and other forms of creative expression.",
            "I'm deeply empathetic and often absorb others' emotions.",
        ]
    },
    "ENFJ": {
        "words": ["inspire", "lead", "empathy", "community", "growth", "support",
                  "connect", "mentor", "harmony", "people", "motivate", "teach",
                  "charisma", "vision", "warmth", "relationship", "potential", "together"],
        "phrases": [
            "I love helping people grow and reach their full potential.",
            "I naturally inspire others and build strong community connections.",
            "I'm passionate about mentoring and supporting those around me.",
            "I feel most fulfilled when I'm making a positive difference.",
            "I have a natural ability to understand and empathize with others.",
            "I'm deeply invested in maintaining harmony in my relationships.",
            "People often come to me for advice and emotional support.",
            "I believe in the collective and love bringing people together.",
        ]
    },
    "ENFP": {
        "words": ["enthusiastic", "creative", "people", "possibility", "inspire",
                  "energy", "connection", "freedom", "adventure", "spontaneous",
                  "empathy", "passion", "authentic", "curious", "explore", "joy"],
        "phrases": [
            "I get genuinely excited about people and new possibilities!",
            "I love connecting with others and learning their unique stories.",
            "Life is an adventure and I want to explore every corner of it.",
            "I'm full of enthusiasm and can inspire others easily.",
            "I thrive on creativity, freedom, and human connection.",
            "I often start many projects because every idea excites me.",
            "I see potential in every person and situation I encounter.",
            "I follow my heart and live with passion and authenticity.",
        ]
    },
    "ISTJ": {
        "words": ["responsibility", "duty", "reliable", "organized", "thorough",
                  "tradition", "detail", "systematic", "dependable", "honest",
                  "procedure", "structure", "loyal", "practical", "consistent", "rules"],
        "phrases": [
            "I take my responsibilities very seriously and always follow through.",
            "I believe in doing things the right way, step by step.",
            "I'm reliable, dependable, and consistent in everything I do.",
            "I prefer clear rules and established procedures over ambiguity.",
            "I value tradition and respect systems that have proven to work.",
            "I'm thorough in my work and always double-check important details.",
            "I believe hard work and honesty are the foundations of success.",
            "I keep my commitments and expect others to do the same.",
        ]
    },
    "ISFJ": {
        "words": ["care", "support", "harmony", "tradition", "loyal", "helpful",
                  "detail", "patient", "warmth", "protect", "family", "community",
                  "service", "reliable", "nurture", "considerate", "humble", "dedicated"],
        "phrases": [
            "I love taking care of the people who matter most to me.",
            "I remember the little details that show I genuinely care.",
            "I find deep satisfaction in being helpful and supportive to others.",
            "I'm loyal and dedicated to the people and causes I believe in.",
            "I prefer harmony and will go out of my way to avoid conflict.",
            "I work quietly behind the scenes to make sure everything runs smoothly.",
            "Family and close friends are the most important things in my life.",
            "I take pride in being dependable and someone others can count on.",
        ]
    },
    "ESTJ": {
        "words": ["organize", "lead", "efficient", "responsibility", "rule", "order",
                  "direct", "manage", "practical", "accountability", "structure", "goal",
                  "standard", "clear", "execute", "firm", "decisive", "community"],
        "phrases": [
            "I believe in clear rules, order, and holding people accountable.",
            "I'm a natural manager who knows how to organize people and resources.",
            "I take charge and make sure everything runs efficiently.",
            "I value hard work, discipline, and getting things done right.",
            "I set clear expectations and follow through on my commitments.",
            "I believe in strong structures and proven methods.",
            "I lead by example and expect the same dedication from my team.",
            "I'm direct and honest, even when the truth is uncomfortable.",
        ]
    },
    "ESFJ": {
        "words": ["community", "harmony", "care", "social", "support", "loyal",
                  "warm", "organize", "people", "tradition", "help", "friendly",
                  "responsible", "nurture", "cooperate", "relationship", "share", "include"],
        "phrases": [
            "I love organizing social events and making everyone feel included.",
            "I thrive on connecting with people and building strong communities.",
            "I'm always ready to lend a hand and support those around me.",
            "I deeply care about maintaining harmony in my relationships.",
            "I put others' needs before my own because it brings me joy.",
            "I'm the one who remembers birthdays and makes people feel special.",
            "I love sharing experiences and creating memories with others.",
            "I'm deeply loyal to my friends and family and will always be there.",
        ]
    },
    "ISTP": {
        "words": ["practical", "analyze", "tool", "logical", "fix", "explore",
                  "efficient", "calm", "observe", "hands-on", "mechanic", "problem",
                  "independent", "adapt", "direct", "facts", "craft", "troubleshoot"],
        "phrases": [
            "I learn best by taking things apart and figuring out how they work.",
            "I'm calm under pressure and focus on practical solutions.",
            "I prefer action over endless discussion and analysis paralysis.",
            "I'm highly observant and good at spotting inefficiencies.",
            "I like working with my hands and mastering technical skills.",
            "I'm independent and prefer to figure things out on my own.",
            "I adapt quickly to changing situations without getting flustered.",
            "I value efficiency and despise unnecessary rules and bureaucracy.",
        ]
    },
    "ISFP": {
        "words": ["art", "beauty", "gentle", "present", "feeling", "aesthetic",
                  "kind", "spontaneous", "nature", "creative", "harmony", "loyal",
                  "explore", "freedom", "authentic", "sensitive", "quiet", "experience"],
        "phrases": [
            "I find beauty in the small, everyday moments of life.",
            "I express myself through art, music, or other creative outlets.",
            "I live in the present moment and appreciate sensory experiences.",
            "I'm gentle and deeply caring toward the people I love.",
            "I value my freedom and dislike being constrained by rigid rules.",
            "I'm more of a doer than a talker—I show love through actions.",
            "Nature and beauty deeply move me and restore my spirit.",
            "I'm highly attuned to my emotions and the feelings of others.",
        ]
    },
    "ESTP": {
        "words": ["action", "bold", "practical", "energetic", "risk", "present",
                  "social", "quick", "persuade", "adapt", "fun", "competitive",
                  "direct", "problem", "solve", "thrill", "negotiate", "confident"],
        "phrases": [
            "I love jumping into action and solving problems on the fly.",
            "I'm energetic, bold, and always up for a new challenge.",
            "I thrive in the moment and adapt quickly to any situation.",
            "I'm naturally persuasive and good at reading people.",
            "I prefer doing over theorizing—let's get moving!",
            "I love the thrill of taking calculated risks and reaping rewards.",
            "I'm highly observant and can spot opportunities others miss.",
            "I enjoy competitive environments and love to win.",
        ]
    },
    "ESFP": {
        "words": ["fun", "social", "entertain", "present", "energy", "spontaneous",
                  "people", "perform", "celebrate", "warm", "friendly", "joy",
                  "experience", "live", "moment", "connect", "playful", "generous"],
        "phrases": [
            "I bring energy and fun wherever I go!",
            "I love being around people and making everyone laugh.",
            "I live in the moment and enjoy every experience to the fullest.",
            "I'm spontaneous and love surprises and new adventures.",
            "I'm a natural entertainer and love being the center of attention.",
            "I make friends easily and genuinely enjoy every person I meet.",
            "Life is too short not to celebrate and have fun every day.",
            "I'm generous with my time, energy, and affection for others.",
        ]
    },
}

def generate_post(mbti_type: str) -> str:
    """
    Generate a realistic social media post for a given MBTI type.
    
    The post combines:
    - 2-4 type-specific phrases
    - Random filler sentences
    - Type-specific vocabulary sprinkled in
    
    This simulates the Kaggle MBTI dataset's 'posts' column which
    contains pipe-separated social media posts from each user.
    """
    patterns = TYPE_PATTERNS[mbti_type]
    
    num_posts = random.randint(3, 6)
    posts = []
    
    for _ in range(num_posts):
        # Either use a preset phrase or generate one with keywords
        if random.random() < 0.6:
            phrase = random.choice(patterns["phrases"])
        else:
            # Build a sentence from keyword vocabulary
            words = random.sample(patterns["words"], k=random.randint(2, 4))
            phrase = f"I think about {words[0]} and {words[1]} a lot."
        
        # Add some noise / variation
        starters = [
            "Honestly, ", "I feel like ", "Sometimes I wonder if ", "",
            "People often say ", "I've noticed that ", "It's interesting that ",
        ]
        phrase = random.choice(starters) + phrase
        posts.append(phrase)
    
    # Join with pipe separator (Kaggle MBTI format)
    return "|||".join(posts)


def generate_dataset(samples_per_type: int = SAMPLES_PER_TYPE) -> None:
    """
    Generate the full MBTI dataset and save as CSV.
    
    Output format mirrors the Kaggle MBTI 500 dataset:
    - 'type': MBTI type string (e.g. 'INTJ')
    - 'posts': Pipe-separated social media posts
    """
    os.makedirs(OUTPUT_PATH.parent, exist_ok=True)
    
    rows = []
    for mbti_type in MBTI_TYPES:
        for _ in range(samples_per_type):
            rows.append({
                "type": mbti_type,
                "posts": generate_post(mbti_type),
            })
    
    # Shuffle to avoid sequential type ordering
    random.shuffle(rows)
    
    with open(OUTPUT_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["type", "posts"])
        writer.writeheader()
        writer.writerows(rows)
    
    print(f"Dataset generated: {OUTPUT_PATH}")
    print(f"   Total samples : {len(rows)}")
    print(f"   Samples/type  : {samples_per_type}")
    print(f"   Types         : {', '.join(MBTI_TYPES)}")


if __name__ == "__main__":
    generate_dataset()
