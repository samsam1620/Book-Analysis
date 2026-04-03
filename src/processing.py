import pandas as pd
from collections import Counter
import re

def find_power_authors(master_df):
    author_stats = master_df.groupby('author').agg(
    book_count = ('title_clean' ,'count'),
    reviews = ('num_reviews','sum'),
    rating =('average_rating' ,'mean')
    ).reset_index()

    power_authors = author_stats[
        (author_stats['book_count'] > 5) &
        (author_stats['reviews'] > 2000) &
        (author_stats['rating'] > 4)

    ].sort_values(by = 'reviews' , ascending=False)

    return power_authors


def failed_books(master_df):
    fail_df = master_df[(master_df['average_rating'] < 3.4) & (master_df['num_reviews'] > 100) 
                    &(master_df['year_of_publication'] >= 2014) ]

    fail_df = fail_df.explode(['review_content','likes_on_review','review_date'])
    fail_df['review_date'] = pd.to_datetime(fail_df['review_date'], errors='coerce')

    # 2. Convert Likes to Integers (filling NaNs with 0)
    fail_df['like_on_review'] = pd.to_numeric(fail_df['likes_on_review'], errors='coerce').fillna(0).astype(int)
    fail_df['review_content'] = fail_df['review_content'].fillna('no review')
    return fail_df


def get_common_words(text_series):
    all_text = " ".join(text_series.astype(str)).lower()
    words = re.findall(r'\w+', all_text)
    # Filter out common 'stop words' (the, and, a, etc.)
    stopwords = {'the', 'and', 'was', 'to', 'of', 'in', 'it', 'is', 'with','this','that','have','like','from','book',
                 'been','some','author','really','what','about','there','they','when','only','think','than','will','first',
                 'think','them','know','which','people','then','want','into','just','their','would','because','going',
                 'very','after','also','atticus','life','even','books','here','were','things','good','many','being','these',
                 'review','other','little','girl','where','club','much','louise','deenie','could','back','something','while','novel',
                 'school','chuck','melania','another','through','years','makes','never','your','thing','most','palahniuk','most',
                 'those','thought','doesn','should','well','made','white','girls','ever','maybe','right','didn','actually','love'}
    meaningful_words = [w for w in words if w not in stopwords and len(w) > 3]
    return Counter(meaningful_words).most_common(15)


def gem_books(master_df):
    min_reviews = 100
    max_reviews = 800
    min_rating = 4.4

# 2. Filter the data
    hidden_gems = master_df[
    (master_df['num_reviews'] >= min_reviews) & 
    (master_df['num_reviews'] <= max_reviews) & 
    (master_df['average_rating'] >= min_rating) &
    (master_df['year_of_publication'] >=2014)
    ]

# 3. Sort by rating (highest first) and then by reviews (lowest first)
    hidden_gems = hidden_gems.sort_values(by=['average_rating', 'num_reviews'], ascending=[False, True])

    return hidden_gems

def shelf_life_of_books(master_df):
    shelf_df = master_df[(master_df['year_of_publication'] >= 2000)]
                     
    shelf_df = shelf_df.explode(['review_content','likes_on_review','review_date'])
    shelf_df['review_date'] = pd.to_datetime(shelf_df['review_date'], errors='coerce')

#  Convert Likes to Integers (filling NaNs with 0)
    shelf_df['like_on_review'] = pd.to_numeric(shelf_df['likes_on_review'], errors='coerce').fillna(0).astype(int)
    shelf_df['review_content'] = shelf_df['review_content'].fillna('no review')

    latest_review_year = shelf_df.groupby('title_clean')['review_date'].max().dt.year
    master_df['latest_review_year'] = master_df['title_clean'].map(latest_review_year)
    master_df['shelf_life'] = master_df['latest_review_year'] - master_df['year_of_publication']


    master_df['shelf_life'] = master_df['shelf_life'].fillna(0).astype(int)
    shelf_book_df = master_df[(master_df['shelf_life'] > 0)]
    shelf_book_df.sort_values(by ='shelf_life',ascending=False)

    return shelf_book_df

def genre_shelf_life(genre_df , master_df):
    genre_df['shelf_life'] = master_df['shelf_life']
    sum_genre_shelf = genre_df.groupby('genres')[['shelf_life']].sum()
    genre_shelf_flat = sum_genre_shelf.reset_index()
    genre_shelf_flat=  genre_shelf_flat.sort_values(by ='shelf_life', ascending= False)
    genre_fad = genre_shelf_flat [(genre_shelf_flat['shelf_life'] > 0)]
    genre_fad = genre_fad.sort_values(by ='shelf_life', ascending= True)

    return genre_shelf_flat , genre_fad





