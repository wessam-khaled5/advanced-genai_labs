from tools import search_files, search_db, search_online

def run_agent(user_input):

   
    
    if "AI" in user_input or "Machine Learning" in user_input:
        return search_files(user_input)

    elif "what" in user_input.lower():
        return search_db(user_input)

    else:
        return search_online(user_input)