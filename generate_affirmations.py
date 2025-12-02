import csv
import uuid
from datetime import datetime, timedelta
import random

# Sample affirmation content
affirmation_templates = [
    "I am worthy of love and respect.",
    "I choose to be happy and grateful today.",
    "I am capable of achieving my goals.",
    "I trust in my ability to overcome challenges.",
    "I am growing and learning every day.",
    "I deserve success and abundance.",
    "I am confident in my unique abilities.",
    "I choose to focus on the positive.",
    "I am strong, resilient, and brave.",
    "I believe in myself and my dreams.",
    "I am surrounded by love and support.",
    "I am making progress every single day.",
    "I am enough just as I am.",
    "I embrace change and new opportunities.",
    "I am creating the life I desire.",
    "I radiate positivity and joy.",
    "I am in control of my thoughts and emotions.",
    "I attract success and prosperity.",
    "I am grateful for all that I have.",
    "I choose peace over worry.",
    "I am worthy of my dreams coming true.",
    "I trust the journey of my life.",
    "I am becoming the best version of myself.",
    "I release all negativity and embrace positivity.",
    "I am open to receiving abundance.",
    "I have the power to create change.",
    "I am deserving of good things.",
    "I choose to see the good in every situation.",
    "I am proud of how far I have come.",
    "I trust my intuition and inner wisdom.",
    "I am filled with energy and enthusiasm.",
    "I am capable of handling whatever comes my way.",
    "I choose to be kind to myself.",
    "I am worthy of respect and dignity.",
    "I believe in my potential.",
    "I am creating positive change in my life.",
    "I am surrounded by opportunities.",
    "I choose to live in the present moment.",
    "I am grateful for my journey.",
    "I trust that everything works out for my highest good.",
    "I am confident in my decisions.",
    "I am attracting positive experiences.",
    "I choose to let go of what no longer serves me.",
    "I am worthy of happiness and joy.",
    "I believe in the power of my dreams.",
    "I am open to new possibilities.",
    "I choose to focus on solutions, not problems.",
    "I am deserving of love and kindness.",
    "I trust in the timing of my life.",
    "I am creating a life I love.",
    "I radiate confidence and self-assurance.",
    "I am grateful for this moment.",
    "I choose to be optimistic about my future.",
    "I am strong enough to face my fears.",
    "I believe in my ability to succeed.",
    "I am worthy of all the good things life has to offer.",
    "I choose to embrace my uniqueness.",
    "I am making a positive difference.",
    "I trust myself to make the right choices.",
    "I am filled with hope and possibility.",
    "I choose to be patient with myself.",
    "I am deserving of peace and tranquility.",
    "I believe in my creative potential.",
    "I am open to learning and growing.",
    "I choose to celebrate my achievements.",
    "I am worthy of success in all areas of my life.",
    "I trust that I am exactly where I need to be.",
    "I am creating healthy boundaries.",
    "I radiate love and compassion.",
    "I am grateful for my strengths.",
    "I choose to forgive myself and others.",
    "I am capable of amazing things.",
    "I believe in the beauty of my journey.",
    "I am worthy of taking up space.",
    "I choose to honor my needs and desires.",
    "I am attracting wonderful people into my life.",
    "I trust in my ability to heal and grow.",
    "I am filled with courage and determination.",
    "I choose to be gentle with myself.",
    "I am deserving of rest and relaxation.",
    "I believe in my capacity for change.",
    "I am open to receiving help and support.",
    "I choose to speak kindly to myself.",
    "I am worthy of pursuing my passions.",
    "I trust that challenges help me grow.",
    "I am creating balance in my life.",
    "I radiate inner peace and calm.",
    "I am grateful for my resilience.",
    "I choose to focus on what I can control.",
    "I am capable of overcoming obstacles.",
    "I believe in my worthiness.",
    "I am worthy of expressing my authentic self.",
    "I choose to embrace imperfection.",
    "I am attracting positive energy.",
    "I trust in my strength and courage.",
    "I am filled with gratitude and appreciation.",
    "I choose to be present and mindful.",
    "I am deserving of compassion and understanding.",
    "I believe in the power of positive thinking.",
    "I am open to abundance in all forms.",
    "I choose to release fear and doubt.",
]

# Sample tags
tag_options = [
    "motivation", "positivity", "confidence", "gratitude", "self-love",
    "success", "happiness", "peace", "strength", "courage",
    "growth", "abundance", "health", "wellness", "mindfulness",
    "resilience", "empowerment", "joy", "healing", "inspiration",
    "balance", "creativity", "focus", "determination", "optimism",
    "self-care", "compassion", "forgiveness", "acceptance", "transformation"
]

def generate_affirmations(num_rows=1000):
    """Generate sample affirmation data."""
    affirmations = []
    
    for i in range(num_rows):
        # Generate UUID
        affirmation_id = str(uuid.uuid4())
        
        # Select or create affirmation content
        if i < len(affirmation_templates):
            content = affirmation_templates[i]
        else:
            # Reuse templates with slight variations
            base = affirmation_templates[i % len(affirmation_templates)]
            content = base
        
        # Generate random tags (1-5 tags per affirmation)
        num_tags = random.randint(1, 5)
        tags = random.sample(tag_options, num_tags)
        # Format tags as PostgreSQL array: {tag1,tag2,tag3}
        tags_str = "{" + ",".join(tags) + "}"
        
        # Generate timestamp (random time in the past 365 days)
        days_ago = random.randint(0, 365)
        hours_ago = random.randint(0, 23)
        minutes_ago = random.randint(0, 59)
        timestamp = datetime.now() - timedelta(days=days_ago, hours=hours_ago, minutes=minutes_ago)
        timestamp_str = timestamp.strftime('%Y-%m-%d %H:%M:%S%z')
        
        affirmations.append([affirmation_id, content, tags_str, timestamp_str])
    
    return affirmations

def write_csv(filename, data):
    """Write data to CSV file."""
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        # Write header
        writer.writerow(['id', 'content', 'tags', 'last_updated'])
        # Write data
        writer.writerows(data)

if __name__ == "__main__":
    print("Generating 1000 affirmations...")
    affirmations = generate_affirmations(1000)
    
    output_file = "affirmations_data.csv"
    write_csv(output_file, affirmations)
    
    print(f"✓ Successfully generated {output_file} with 1000 rows")
    print(f"\nTo import into PostgreSQL, use:")
    print(f"\\copy affirmation(id, content, tags, last_updated) FROM '{output_file}' WITH (FORMAT csv, HEADER true);")
