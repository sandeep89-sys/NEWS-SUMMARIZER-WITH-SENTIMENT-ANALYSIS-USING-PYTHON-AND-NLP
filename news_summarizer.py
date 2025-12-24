import tkinter as tk
import nltk
from textblob import TextBlob
from newspaper import Article

def summarize():
    url = utext.get('1.0', "end").strip()

    article = Article(url)

    article.download()
    article.parse()
    article.nlp()

    title.config(state='normal')
    author.config(state='normal')
    publication.config(state='normal')
    summary.config(state='normal')
    sentiment.config(state='normal')

    title.delete('1.0', 'end')
    title.insert('1.0', article.title)

    author.delete('1.0', 'end')
    author.insert('1.0', ", ".join(article.authors))

    publication.delete('1.0', 'end')
    publication.insert('1.0', str(article.publish_date))

    summary.delete('1.0', 'end')
    summary.insert('1.0', article.summary)

    analysis = TextBlob(article.text)
    polarity = analysis.polarity
    sentiment_value = "positive" if polarity > 0 else "negative" if polarity < 0 else "neutral"
    sentiment.delete('1.0', 'end')
    sentiment.insert('1.0', f'Polarity: {polarity}, Sentiment: {sentiment_value}')

    title.config(state='disabled')
    author.config(state='disabled')
    publication.config(state='disabled')
    summary.config(state='disabled')
    sentiment.config(state='disabled')


# GUI Setup
root = tk.Tk()
root.title("News Summarizer")
root.geometry('1200x900')  # Increased height for better layout

# Title
tlabel = tk.Label(root, text="Title")
tlabel.pack()
title = tk.Text(root, height=1, width=140, bg='#dddddd')
title.config(state='disabled')
title.pack()

# Author
alabel = tk.Label(root, text="Author")
alabel.pack()
author = tk.Text(root, height=1, width=140, bg='#dddddd')
author.config(state='disabled')
author.pack()

# Publishing Date
plabel = tk.Label(root, text="Publishing Date")
plabel.pack()
publication = tk.Text(root, height=1, width=140, bg='#dddddd')
publication.config(state='disabled')
publication.pack()

# Summary
slabel = tk.Label(root, text="Summary")
slabel.pack()
summary = tk.Text(root, height=10, width=140, bg='#dddddd')
summary.config(state='disabled')
summary.pack()

# Sentiment Analysis
selabel = tk.Label(root, text="Sentiment Analysis")
selabel.pack()
sentiment = tk.Text(root, height=5, width=140, bg='#dddddd')
sentiment.config(state='disabled')
sentiment.pack()

# URL
ulabel = tk.Label(root, text="Enter URL")
ulabel.pack()
utext = tk.Text(root, height=2, width=140)
utext.pack()

# Summarize Button
btn = tk.Button(root, text="Summarize", command=summarize)
btn.pack(pady=10)

root.mainloop()
