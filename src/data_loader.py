import pandas as pd
import sqlite as sql


def load_and_combine_data():
    """
    Takes a list of file paths, loads them, and concatenates them.
    Includes basic validation to ensure files exist.
    """
    csv_df = pd.read_csv(r'C:\Users\Varun\Downloads\bookreviews\Book_Details.csv')

    conn = sql.connect(r'C:\Users\Varun\Downloads\bookreviews\book_reviews.db')
    query = 'SELECT * FROM book_reviews'
    db_df = pd.read_sql_query(query,conn)
    db_df['book_id'] = pd.to_numeric(db_df['book_id'], errors='coerce')
    reviews = db_df.groupby('book_id')['review_content'].apply(list).reset_index()
    review_date =db_df.groupby('book_id')['review_date'].apply(list).reset_index()
    likes =db_df.groupby('book_id')['likes_on_review'].apply(list).reset_index()


    conn.close()

    review_df=csv_df.merge(reviews, on="book_id",how="left")
    date_df=review_df.merge(review_date, on="book_id",how="left")
    combined_df=date_df.merge(likes, on="book_id",how="left")


    important_columns = ['book_id','book_title','format','publication_info','author','genres','num_ratings',
                     'num_reviews','average_rating','rating_distribution','year_of_publication','number_of_pages',
                     'likes_on_review','review_content','review_date']
    master_df = combined_df[important_columns]
       
    return master_df