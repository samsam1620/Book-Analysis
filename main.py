# main.py
import pandas as pd
import src.data_cleaning as cleaner 
import src.processing as process
from src.data_loader import load_and_combine_data

def run_analysis():
    print("--- Starting Book Portfolio Audit ---")

    
    # 1. Ingestion (The 50 lines are now just 1 line here!)
    master_df = load_and_combine_data()
    
    # 2. Clean Data (Using your function)
    print("Extracting years...")
    master_df['year_of_publication'] = cleaner.extract_publication_year(master_df)

    #3. Clean Data (rating distribution column)
    print("Extracting Rating Distribution")
    master_df['rating_distribution'] = master_df['rating_distribution'].apply(cleaner.clean_dict_string)
    master_df = cleaner.explode_rating(master_df)


    #4. Clean Data (Book Format Column Expansion)

    master_df = cleaner.book_format_extraction(master_df)

    #5. Removing duplicate books

    master_df = cleaner.remove_dup_books(master_df)

    #6. Cleaning Book Titles

    master_df = cleaner.clean_titles(master_df)

    #7.Creating Genre Dataframe

    genre_df = cleaner.genre_data(master_df)


    

    
    # 3. Process Data
    print("Finding Power Authors:")

    power_authors = process.find_power_authors(master_df)
    power_authors.head()
    

    print('Finding Reasons for Failed Books')

    fail_df = process.failed_books(master_df)
    print(process.get_common_words(fail_df['review_content']))

    print('Finding Hidden Gems')
    hidden_gems = process.gem_books(master_df)
    print(hidden_gems[['title_clean', 'author', 'average_rating', 'num_reviews']].head(10))

    print('Finding Shelf Life Of Books')
    shelf_life_books = process.shelf_life_of_books(master_df)
    print(shelf_life_books[['title_clean', 'shelf_life']].head(15))

    print('Finding Shelf Life By Genre')
    genre_shelf_flat , genre_fad = process.genre_shelf_life(genre_df , master_df)

    print('Genres With High Shelf Life')
    genre_shelf_flat.head(10)

    print('Genres With Low Shelf Life')
    genre_fad.head(10)


    # 4. Export Results
    master_df.to_csv('data/final_report.csv', index=False)
    print("Success! Report saved to data/folder.")

# This ensures the code only runs if you execute this file directly
if __name__ == "__main__":
    run_analysis()