import re
import pandas as pd
import ast
import ftfy


def extract_publication_year(master_df):
   
   '''

   
   '''
   master_df['year_of_publication'] = master_df['publication_info'].str.extract(r'(\d{4})')
   master_df['year_of_publication'] = pd.to_numeric(master_df['year_of_publication'], errors='coerce')
   return master_df


def clean_dict_string(val):

    '''
    
    
    '''
    if pd.isna(val): 
        return None
    
    # 1. Ensure it's a string
    val = str(val)
    
    # 2. This regex finds a comma that is between two digits and removes it
    # Change '3,450' to '3450'
    cleaned_val = re.sub(r'(?<=\d),(?=\d)', '', val)
    
    try:
        # 3. Now convert the cleaned string to a real dictionary
        return ast.literal_eval(cleaned_val)
    except Exception as e:
        # If it still fails, let's see why
        return None


def explode_rating(master_df):
    rating_expansion = master_df['rating_distribution'].apply(pd.Series).astype(float).fillna(0)
    rating_expansion = rating_expansion.rename(columns={
    '1': 'star_1', 
    '2': 'star_2', 
    '3': 'star_3', 
    '4': 'star_4', 
    '5': 'star_5'
})
    master_df = pd.concat([master_df, rating_expansion], axis=1)
    return master_df


def extract_first_element(x):
    """
    Takes a list and returns the first element as a string.
    Returns None if the list is empty or not a list.
    """
    # Check if the cell contains a list and is not empty
    if isinstance(x, list) and len(x) > 0:
        return x[0]
    else:
        return None

def book_format_extraction(master_df):
    master_df = master_df.dropna(subset=['book_title'])

    master_df['format'] = master_df['format'].apply(ast.literal_eval)

    master_df['temp_str'] = master_df['format'].apply(extract_first_element)
   
    new_cols = master_df['temp_str'].str.split(',', expand=True)
    new_cols.columns = ['pages', 'book_format','NAN']

    master_df = pd.concat([master_df, new_cols[['pages', 'book_format']]], axis=1)
    master_df = master_df.drop(columns=['book_format'])
    master_df = master_df.drop(columns=['format','rating_distribution','temp_str', 'pages'])

    return master_df

def remove_dup_books(master_df):
    duplicate_rows = master_df[master_df.duplicated(subset=['book_title','author'])]
    master_df['book_title'] = master_df['book_title'].str.strip()
    master_df['author'] = master_df['author'].str.strip()
    master_df = master_df.drop_duplicates(subset=['book_id','author'], keep=False)
    return master_df


def clean_titles(master_df):

# This handles â€™ -> ' and other common encoding errors
    master_df['title_clean'] = master_df['book_title'].apply(ftfy.fix_text)
    master_df = master_df.drop(columns=['book_title'])

def genre_data(master_df):
    master_df['genres'] = master_df['genres'].apply(ast.literal_eval)
    genre_df = master_df.explode('genres')
    return genre_df





