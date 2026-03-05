import wikipedia


def search_wikipedia(query):

    try:

        page = wikipedia.page(query)

        summary = wikipedia.summary(query, sentences=5)

        return summary, page.url

    except:

        return "No Wikipedia information found.", None