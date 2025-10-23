import os
import re
import torch
import csv
import datetime
import threading
from transformers import BertTokenizer, BertForSequenceClassification
from scipy.special import softmax
from collections import defaultdict

DIR = r"C:Users\Angelo\downloads\dataset dump\final articles4.2"
output_csv = os.path.join(DIR, "sentiment_scores.csv")

def load_finbert():
    model_name = "yiyanghkust/finbert-tone"
    tokenizer = BertTokenizer.from_pretrained(model_name)
    model = BertForSequenceClassification.from_pretrained(model_name)
    return tokenizer, model

def analyze_sentiment(text, tokenizer, model):
    # split into chunks as needed bec. of BERT's limit of 512 tokens per instance
    chunks = [text[i:i+512] for i in range(0, len(text), 512)]
    sentiment_scores = []
    for chunk in chunks:
        inputs = tokenizer(chunk, return_tensors="pt", truncation = True, padding=True, max_length=512)
        with torch.no_grad():
            outputs = model(**inputs)
            scores = outputs.logits.numpy()[0]
            probabilities = softmax(scores)
            # softmax(scores) is basically a set of 3 numbers, Neutral, Positive, and Negative, in that order
            sentiment_scores.append(probabilities[1] - probabilities[2]) # Positive - Negative
    return sum(sentiment_scores) / len(sentiment_scores) if sentiment_scores else 0.0

def read_text_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return None

def extract_date_from_folder(folder_name):
    match = re.search(r"(\d{4})-(w+)-(\d{1,2})", folder_name)
    if match:
        year, month_name, day = match.groups()
        try:
            month = datetime.datetime.strptime(month_name, "%B").month
            return datetime.date(int(year), month, int(day))
        except ValueError:
            return None
    return None

def process_folder(folder_path, date, writer, tokenizer, model):
    print(f"Processing folder: {folder_path}")
    sentiment_scores = []

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        if os.path.isfile(file_path):
            text = read_text_file(file_path)
            if text:
                sentiment_score = analyze_sentiment(text, tokenizer, model)
                sentiment_scores.append(sentiment_score)
                print(f"Processed file: {filename} | Sentiment Score: {sentiment_score}")

    avg_sentiment = sum(sentiment_scores) / len(sentiment_scores) if sentiment_scores else None
    writer.writerow([date, avg_sentiment])
    print(f"Completed processing folder: {folder_path} | Final Sentiment Score: {avg_sentiment}")

# Initializing stuff starts here
tokenizer, model = load_finbert()
print("beeboop finbert is here")

# Open CSV file to write
with open(output_csv, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Date", "Sentiment Score"])
    csvfile.flush() # write on the csv after every folder so progress is preserved

    for foldername in os.listdir(DIR):
        folder_path = os.path.join(DIR, foldername)
        if os.path.isdir(folder_path):
            date = extract_date_from_folder(foldername)
            if date:
                process_folder(folder_path, date, writer, tokenizer, model)
                csvfile.flush()

print(f"SENTIMENT IS DONE YAY ITS NOW IN {output_csv}")