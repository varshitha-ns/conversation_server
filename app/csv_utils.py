import csv
import os

def save_to_csv(transcript, summary, sentiment, filename='call_analysis.csv'):
    """
    Saves the transcript, summary, and sentiment to a CSV file.
    Adds a header row if the file is being created.
    """
    # Check if the file exists to determine if we need to write the header
    write_header = not os.path.exists(filename)

    with open(filename, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        
        if write_header:
            writer.writerow(['Transcript', 'Summary', 'Sentiment'])
        
        writer.writerow([transcript, summary, sentiment])
