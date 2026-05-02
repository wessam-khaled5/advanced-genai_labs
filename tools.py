import os
from db import connect_db


BASE_DIR = os.path.dirname(os.path.abspath(__file__))



def normalize(text):
    return text.lower().replace("?", "").strip()



def search_files(query):
    try:
        file1_path = os.path.join(BASE_DIR, "file1.txt")
        file2_path = os.path.join(BASE_DIR, "file2.txt")

        with open(file1_path, "r") as f1, open(file2_path, "r") as f2:
            data = f1.read() + "\n" + f2.read()

        data = normalize(data)
        query_words = normalize(query).split()

      
        for word in query_words:
            if word in data:
                return data

        return "No relevant info in files."

    except Exception as e:
        return f"Error reading files: {str(e)}"



def search_db(query):
    try:
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("SELECT question, answer FROM faq")
        results = cursor.fetchall()

        query = normalize(query)

        for q, a in results:
            if normalize(q) == query:
                return a

        return "No result in database."

    except Exception as e:
        return f"Database error: {str(e)}"

    finally:
        try:
            cursor.close()
            conn.close()
        except:
            pass



def search_online(query):
    return f"Simulated online search result for: {query}"