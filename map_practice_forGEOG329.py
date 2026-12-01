import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
import random
from colorama import Fore, Style, init

# Initialize colorama for terminal formatting
init(autoreset=True)

def load_countries_from_csv(file_path):
    """
    Imports CSV and extracts unique country names from Column B (index 1).
    """
    try:
        # Read CSV without assuming headers first, accessing column index 1 (Column B)
        df = pd.read_csv(file_path)
        
        # Get column B by positional index (1)
        country_series = df.iloc[:, 1].dropna().astype(str).str.strip()
        
        # Create a list of unique countries
        country_list = country_series.unique().tolist()
        return country_list
    except Exception as e:
        print(f"{Fore.RED}Error loading CSV file: {e}")
        return []

def load_world_map():
    """
    Connects to Natural Earth vector dataset via GeoPandas (World Map API equivalent).
    """
    print("Loading world map data...")
    url = "https://naciscdn.org/naturalearth/110m/cultural/ne_110m_admin_0_countries.zip"
    try:
        world = gpd.read_file(url)
        return world
    except Exception as e:
        print(f"{Fore.RED}Failed to load world map data: {e}")
        return None

def display_country_map(world, country_name):
    """
    Displays the world map highlighting the target country, hiding labels/names.
    """
    plt.close('all')  # Close any previous plots
    fig, ax = plt.subplots(figsize=(12, 6))

    # Normalize name matching between CSV and Natural Earth dataset
    # Natural Earth uses 'NAME' or 'ADMIN' column
    target_geo = world[world['NAME'].str.lower() == country_name.lower()]
    
    if target_geo.empty:
        # Fallback search if exact match isn't found in dataset
        target_geo = world[world['ADMIN'].str.lower() == country_name.lower()]

    # Plot base world map (gray with white borders)
    world.plot(ax=ax, color='lightgray', edgecolor='white')

    if not target_geo.empty:
        # Highlight target country in bright red
        target_geo.plot(ax=ax, color='red', edgecolor='black')
        
        # Zoom map to region with a bit of padding around the target
        bounds = target_geo.total_bounds  # [minx, miny, maxx, maxy]
        x_margin = max((bounds[2] - bounds[0]) * 0.5, 10)
        y_margin = max((bounds[3] - bounds[1]) * 0.5, 10)
        
        ax.set_xlim(bounds[0] - x_margin, bounds[2] + x_margin)
        ax.set_ylim(bounds[1] - y_margin, bounds[3] + y_margin)
    else:
        print(f"{Fore.YELLOW}Warning: '{country_name}' was not found in the spatial map dataset.")

    # Remove axes, titles, and ticks so no name or location metadata is shown
    ax.set_axis_off()
    plt.title("Identify the highlighted country (Red)", fontsize=14)
    plt.ion()  # Turn on interactive mode
    plt.show()

def run_quiz(csv_path):
    # 1 & 2. Load countries from column B
    country_list = load_countries_from_csv(csv_path)
    if not country_list:
        print("No countries found. Exiting program.")
        return

    # 3. Load world map data
    world_map = load_world_map()
    if world_map is None:
        return

    # Shuffle countries for the quiz loop
    random.shuffle(country_list)
    score = 0

    print(f"\n{Fore.CYAN}--- World Geography Map Quiz ---")
    print(f"Loaded {len(country_list)} countries. Type 'exit' anytime to quit.\n")

    for target_country in country_list:
        # 4. Show target country on map without showing its name
        display_country_map(world_map, target_country)

        # 5. Get user input
        user_guess = input(f"{Fore.WHITE}Enter the country name: ").strip()

        if user_guess.lower() == 'exit':
            break

        # 6. Verify perfect match
        if user_guess.strip().lower() == target_country.strip().lower():
            print(f"{Fore.GREEN}✔ Correct! Perfect match.\n")
            score += 1
        else:
            print(f"{Fore.RED}✘ Incorrect. The correct answer was: {Fore.YELLOW}{target_country}\n")

    plt.close('all')
    print(f"{Fore.CYAN}Quiz Finished! Final Score: {score}/{len(country_list)}")

if __name__ == "__main__":
    # Replace with the path to your CSV file
    CSV_FILE_PATH = "/Users/kobashirio/countries.csv"
    run_quiz(CSV_FILE_PATH)