import os
import re

folder_path = r"C:\Users\USER\scraped_gma4"
output_file = os.path.join(folder_path, "extracted_urls.txt")

extracted_urls = []

# Iterate through all text files in the folder
for filename in os.listdir(folder_path):
    if filename.endswith(".txt"):
        file_path = os.path.join(folder_path, filename)

        # Read the file contents
        with open(file_path, "r", encoding="utf-8") as file:
            lines = file.readlines()

        # Extract the cleaned URL
        for line in lines:
            match = re.search(r"Permanent URL: (https://www\.gmanetwork\.com/news[^\s]+)", line)
            if match:
                extracted_urls.append(match.group(1))

# Write extracted URLs to a new file with a placeholder comment
with open(output_file, "w", encoding="utf-8") as file:
    file.write("# List of extracted URLs for web scraping\n")
    file.writelines(url + "\n" for url in extracted_urls)

print(f"Extraction complete. URLs saved to {output_file}")