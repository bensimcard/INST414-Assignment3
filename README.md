# Pokémon Stat Similarity Analysis: Balancing RPG Archetypes
### Data Science & Game Design Project

## Project Overview
This project utilizes **Euclidean Distance** to identify mathematical clusters within the original 151 Pokémon. By analyzing six core base stats (HP, Attack, Defense, Special Attack, Special Defense, and Speed), this tool identifies which Pokémon are the most mathematically similar to iconic competitive "archetype leaders": 

* **Charizard** (The Balanced Attacker)
* **Snorlax** (The Bulky Tank)
* **Gengar** (The Glass Cannon)

The goal of this analysis is to provide a data-driven framework for a **Lead Game Designer** to balance new monsters based on proven historical data distributions.

---

## Technologies Used
* **Python 3.x**
* **Pandas:** For data manipulation and DataFrame management.
* **Scikit-Learn:** Utilized `StandardScaler` for normalization and `euclidean_distances` for the similarity matrix.
* **PokéAPI:** The RESTful source for all Pokémon base stat data.
* **Urllib & JSON:** For handling API requests and parsing raw responses.

---

## The Data

1.  **Extraction:** A custom Python script pings the PokéAPI for IDs 1–151.
2.  **Validation:** Manual print statements verify the first 3 entries against known values (e.g., Bulbasaur) to ensure API keys are mapped correctly.
3.  **Normalization:** Data is scaled using `StandardScaler` to ensure high-magnitude stats (like Snorlax's HP) do not disproportionately outweigh lower-magnitude stats (like Speed).
4.  **Similarity Calculation:** A 6-dimensional Euclidean distance matrix is generated to find the "nearest neighbors" for our chosen queries.

## How to Run
1.  Clone this repository.
2.  Install dependencies:  
    `pip install pandas scikit-learn`
3.  Run the analysis script:  
    `python pokemon_analysis.py`

---

## Repository Structure
* `pokemon_analysis.py`: Main script containing the scraper and similarity logic.
* `README.md`: Project documentation and process overview.