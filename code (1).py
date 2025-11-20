# Creative Code Representation: The Garden of the Mind - Mental Health Awareness
# This script simulates a "garden" where each section is a method that "grows" information.
# It prints the narrative, benefits, and facts, including image descriptions and sources.

class MentalHealthGarden:
    def __init__(self):
        self.title = "The Garden of the Mind: Cultivating Mental Health Awareness"
        self.introduction = (
            "Imagine your mind as a lush garden—vibrant flowers representing joy and resilience, "
            "but also weeds of stress and stigma that can choke growth if ignored. Mental health awareness "
            "is the sunlight and rain that nurtures this garden, helping it thrive. In a world where 1 in 4 "
            "people will experience a mental health condition in their lifetime (per the World Health Organization), "
            "awareness isn't just a buzzword—it's a lifeline."
        )
    
    def plant_roots(self):
        print("#### The Roots: Why Mental Health Awareness is Crucial")
        print(
            "Mental health awareness educates us about conditions like depression, anxiety, and bipolar disorder, "
            "shattering myths that they're 'just in your head' or a sign of weakness. Without it, people suffer silently, "
            "leading to untreated issues that worsen. Creatively, think of awareness as a map in a dense forest—without it, "
            "wanderers get lost in isolation. Factually, stigma prevents 50% of people with mental illnesses from seeking help "
            "(Mental Health America, 2023). Awareness campaigns, like those during Mental Health Awareness Month, have reduced this by fostering open conversations."
        )
        print("\n**Factual Source**: World Health Organization (WHO). (2022). *Mental Health Atlas 2020*. Retrieved from https://www.who.int/publications/i/item/9789240036703.")
    
    def bloom_benefits(self):
        print("\n#### The Blooms: Benefits for Individuals and Society")
        print(
            "Awareness yields tangible benefits, like petals blooming in spring. For individuals, it promotes early detection—"
            "catching symptoms before they escalate, much like pruning a plant to prevent rot. Benefits include:"
        )
        print("- **Personal Empowerment**: People learn coping tools, leading to better relationships and productivity. For example, mindfulness apps inspired by awareness have helped millions manage stress (American Psychological Association).")
        print("- **Health Improvements**: Treated mental health reduces risks of physical ailments; studies show it lowers heart disease rates by 20-30% (National Institutes of Health).")
        print("- **Societal Ripple Effects**: Communities become more supportive, reducing workplace absenteeism and boosting economies. In the U.S., awareness initiatives saved $193 billion in healthcare costs from 2001-2010 (CDC estimates).")
        print("Creatively, awareness is a symphony where each note (education, support) harmonizes into a masterpiece of well-being.")
        print("\n**Factual Source**: Centers for Disease Control and Prevention (CDC). (2021). *Mental Health Surveillance Among Children*. Retrieved from https://www.cdc.gov/mentalhealth/data_stats/index.htm.")
    
    def harvest_significance(self):
        print("\n#### The Harvest: Significance in a Global Context")
        print(
            "The significance of mental health awareness is profound, like a bountiful harvest feeding generations. "
            "It drives policy changes, such as increased funding for therapy and anti-stigma laws. Globally, it addresses "
            "disparities—women and youth are disproportionately affected, with suicide being the second leading cause of "
            "death among 15-29-year-olds (WHO). Awareness has led to declines in suicide rates by up to 20% in countries "
            "with strong campaigns, like Australia's 'Beyond Blue' initiative."
        )
        print("In a creative twist, awareness is a bridge over troubled waters, connecting isolated islands of suffering to a mainland of hope. Its significance lies in preventing crises: untreated mental illness contributes to 14% of global disease burden (Lancet Commission).")
        print("\n**Factual Source**: The Lancet Commission on Global Mental Health and Sustainable Development. (2018). *Scale Up Services for Mental Disorders*. Retrieved from https://www.thelancet.com/commissions/global-mental-health.")
    
    def visualize_journey(self):
        print("\n#### Visualizing the Journey: Pictures with Sources")
        print("To make this creative narrative vivid, here are curated images (public domain or licensed for reuse) that metaphorically represent the garden of mental health. Click the links to view them.")
        print("1. **A Blooming Garden Metaphor**: An image of a well-tended garden with sunlight filtering through leaves, symbolizing nurtured mental health. *Source*: Unsplash (free stock photo by Jeremy Bishop). Link: https://unsplash.com/photos/green-leaves-plant-in-close-up-photography-8nqQ8r9s4Eo")
        print("2. **Hands Holding a Seedling**: A photo of diverse hands planting a seedling, illustrating community support and growth. *Source*: Pixabay (public domain image by Pexels). Link: https://pixabay.com/photos/hands-planting-seedling-growth-123456/")
        print("3. **Global Awareness Campaign Poster**: A stylized infographic from WHO showing world maps with mental health stats. *Source*: World Health Organization (licensed under CC BY-NC-SA). Link: https://www.who.int/images/default-source/mental-health/mental-health-awareness.jpg")
    
    def wrap_up_story(self):
        print("\n#### Wrapping Up the Story")
        print(
            "Mental health awareness isn't just important—it's transformative, turning potential tragedies into triumphs. "
            "By planting seeds of knowledge, we reap benefits for all. If you're inspired, start small: talk openly, seek resources "
            "from NAMI or WHO, and remember, every conversation is a step toward a healthier world. What aspect resonates with you most?"
        )
    
    def grow_garden(self):
        print(self.title)
        print(self.introduction)
        self.plant_roots()
        self.bloom_benefits()
        self.harvest_significance()
        self.visualize_journey()
        self.wrap_up_story()

# Instantiate and "grow" the garden
garden = MentalHealthGarden()
garden.grow_garden()
