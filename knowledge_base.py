import json
from typing import List, Dict, Any
from langchain_core.documents import Document
from datetime import datetime

class AgriculturalKnowledgeBase:
    def __init__(self):
        self.knowledge_data = self._load_agricultural_knowledge()
    
    def _load_agricultural_knowledge(self) -> List[Dict[str, Any]]:
        """Load comprehensive agricultural knowledge data"""
        return [
            # Crop Management
            {
                "category": "crop_management",
                "title": "Tomato Growing Guide",
                "content": """
                Tomatoes are warm-season crops that require full sun and well-drained soil. 
                Plant after the last frost date when soil temperature reaches 60°F. 
                Space plants 18-24 inches apart in rows 3-4 feet apart. 
                Water deeply 2-3 times per week, avoiding wetting the leaves. 
                Fertilize with balanced NPK fertilizer every 2-3 weeks. 
                Common pests include aphids, hornworms, and whiteflies. 
                Harvest when fruits are fully colored and slightly soft.
                """,
                "metadata": {
                    "crop": "tomato",
                    "season": "warm",
                    "difficulty": "intermediate",
                    "harvest_time": "70-85 days"
                }
            },
            {
                "category": "crop_management",
                "title": "Corn Growing Best Practices",
                "content": """
                Corn requires warm soil (50°F+) and full sun. Plant in blocks for better pollination. 
                Space seeds 6-8 inches apart in rows 30-36 inches apart. 
                Plant 1-2 inches deep in well-drained soil. 
                Side-dress with nitrogen when plants are 12 inches tall. 
                Water 1-1.5 inches per week, especially during tasseling and silking. 
                Harvest when kernels are plump and milky when punctured.
                """,
                "metadata": {
                    "crop": "corn",
                    "season": "warm",
                    "difficulty": "beginner",
                    "harvest_time": "60-100 days"
                }
            },
            {
                "category": "crop_management",
                "title": "Wheat Cultivation",
                "content": """
                Wheat is a cool-season cereal grain. Plant in fall for winter wheat or spring for spring wheat. 
                Requires well-drained soil with pH 6.0-7.5. Plant seeds 1-2 inches deep, 1-2 inches apart. 
                Fertilize with nitrogen in early spring. 
                Monitor for diseases like rust and powdery mildew. 
                Harvest when kernels are hard and moisture content is 13-15%.
                """,
                "metadata": {
                    "crop": "wheat",
                    "season": "cool",
                    "difficulty": "intermediate",
                    "harvest_time": "100-120 days"
                }
            },
            
            # Soil Management
            {
                "category": "soil_management",
                "title": "Soil Testing and pH Management",
                "content": """
                Test soil every 2-3 years for pH, nutrients, and organic matter. 
                Most crops prefer pH 6.0-7.0. Add lime to raise pH or sulfur to lower it. 
                Organic matter should be 3-5% for optimal soil health. 
                Use cover crops to improve soil structure and fertility. 
                Rotate crops to prevent nutrient depletion and disease buildup.
                """,
                "metadata": {
                    "topic": "soil_health",
                    "importance": "high",
                    "frequency": "annual"
                }
            },
            {
                "category": "soil_management",
                "title": "Composting for Farm Use",
                "content": """
                Composting improves soil structure and provides nutrients. 
                Use 2:1 ratio of brown (carbon) to green (nitrogen) materials. 
                Turn pile every 2-3 weeks to maintain 130-160°F temperature. 
                Finished compost should be dark, crumbly, and earthy-smelling. 
                Apply 1-3 inches to soil surface and incorporate 6 inches deep.
                """,
                "metadata": {
                    "topic": "composting",
                    "benefit": "soil_improvement",
                    "time_to_maturity": "3-6 months"
                }
            },
            
            # Pest and Disease Management
            {
                "category": "pest_disease",
                "title": "Integrated Pest Management (IPM)",
                "content": """
                IPM combines biological, cultural, physical, and chemical methods. 
                Monitor pest populations regularly. Use beneficial insects like ladybugs and lacewings. 
                Practice crop rotation and companion planting. 
                Use row covers and traps for physical control. 
                Apply pesticides only as last resort and follow label instructions.
                """,
                "metadata": {
                    "topic": "pest_management",
                    "approach": "integrated",
                    "sustainability": "high"
                }
            },
            {
                "category": "pest_disease",
                "title": "Common Plant Diseases",
                "content": """
                Early blight affects tomatoes and potatoes - remove infected leaves, improve air circulation. 
                Powdery mildew affects many crops - use resistant varieties, proper spacing. 
                Root rot from overwatering - improve drainage, avoid overwatering. 
                Bacterial wilt affects cucurbits - remove infected plants, rotate crops. 
                Prevention through proper spacing, rotation, and resistant varieties is key.
                """,
                "metadata": {
                    "topic": "plant_diseases",
                    "prevention": "key",
                    "treatment": "varies"
                }
            },
            
            # Weather and Climate
            {
                "category": "weather_climate",
                "title": "Frost Protection Methods",
                "content": """
                Monitor weather forecasts for frost warnings. 
                Cover sensitive plants with row covers, blankets, or plastic. 
                Use irrigation to protect crops - water releases heat as it freezes. 
                Plant in raised beds or slopes for better air drainage. 
                Choose frost-resistant varieties for early/late season planting.
                """,
                "metadata": {
                    "topic": "frost_protection",
                    "season": "spring_fall",
                    "urgency": "high"
                }
            },
            {
                "category": "weather_climate",
                "title": "Drought Management",
                "content": """
                Implement water conservation techniques like mulching and drip irrigation. 
                Choose drought-resistant crop varieties. 
                Practice no-till farming to retain soil moisture. 
                Use cover crops to improve water retention. 
                Monitor soil moisture and water deeply but less frequently.
                """,
                "metadata": {
                    "topic": "drought_management",
                    "conservation": "water",
                    "sustainability": "high"
                }
            },
            
            # Livestock Management
            {
                "category": "livestock",
                "title": "Cattle Health and Nutrition",
                "content": """
                Provide clean, fresh water at all times. 
                Feed high-quality hay and pasture grass. 
                Supplement with minerals and salt blocks. 
                Vaccinate according to veterinary schedule. 
                Monitor for signs of illness - lethargy, loss of appetite, unusual behavior. 
                Maintain clean, dry housing and proper ventilation.
                """,
                "metadata": {
                    "animal": "cattle",
                    "focus": "health_nutrition",
                    "importance": "daily"
                }
            },
            {
                "category": "livestock",
                "title": "Poultry Management",
                "content": """
                Provide 2-4 square feet per bird in housing. 
                Feed commercial poultry feed appropriate for age and type. 
                Ensure 14-16 hours of light for egg production. 
                Keep housing clean and well-ventilated. 
                Collect eggs daily to prevent broodiness. 
                Monitor for mites, lice, and other parasites.
                """,
                "metadata": {
                    "animal": "poultry",
                    "focus": "housing_nutrition",
                    "production": "eggs_meat"
                }
            },
            
            # Equipment and Technology
            {
                "category": "equipment",
                "title": "Tractor Maintenance",
                "content": """
                Check oil, coolant, and hydraulic fluid levels regularly. 
                Clean air filters and replace as needed. 
                Grease all fittings according to manufacturer schedule. 
                Check tire pressure and condition. 
                Store in dry, covered area when not in use. 
                Keep maintenance records for warranty and resale value.
                """,
                "metadata": {
                    "equipment": "tractor",
                    "maintenance": "regular",
                    "importance": "safety"
                }
            },
            {
                "category": "equipment",
                "title": "Irrigation System Management",
                "content": """
                Inspect irrigation lines for leaks and damage. 
                Clean filters and emitters regularly. 
                Check water pressure and flow rates. 
                Program controllers for optimal watering times. 
                Winterize systems to prevent freeze damage. 
                Monitor water usage and efficiency.
                """,
                "metadata": {
                    "equipment": "irrigation",
                    "maintenance": "seasonal",
                    "efficiency": "water_conservation"
                }
            }
        ]
    
    def get_documents(self) -> List[Document]:
        """Convert knowledge data to LangChain Documents"""
        documents = []
        for item in self.knowledge_data:
            doc = Document(
                page_content=item["content"],
                metadata={
                    "title": item["title"],
                    "category": item["category"],
                    **item["metadata"]
                }
            )
            documents.append(doc)
        return documents
    
    def get_knowledge_by_category(self, category: str) -> List[Dict]:
        """Get knowledge items by category"""
        return [item for item in self.knowledge_data if item["category"] == category]
    
    def get_crop_specific_knowledge(self, crop: str) -> List[Dict]:
        """Get knowledge specific to a particular crop"""
        return [
            item for item in self.knowledge_data 
            if "crop" in item["metadata"] and item["metadata"]["crop"].lower() == crop.lower()
        ]
