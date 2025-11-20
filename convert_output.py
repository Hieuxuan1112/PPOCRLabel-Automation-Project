import json
import pandas as pd
import os

def convert_label_to_excel(input_file, output_file):
    data_rows = []
    
    page_mapping = {
        "image_01.jpg": 1,
        "image_02.jpg": 2,
        "image_03.jpg": 3,
        "image_04.jpg": 4
    }
    
    print(f"Dang doc file {input_file}...")

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        for line in lines:
            line = line.strip()
            if not line: continue

            try:
                parts = line.split('\t', 1)
                if len(parts) < 2: continue
                
                image_path = parts[0]
                json_content = parts[1]
                
                filename = os.path.basename(image_path)
                page_id = page_mapping.get(filename, 0)

                boxes = json.loads(json_content)
                
                for box in boxes:
                    txt = box.get('transcription', '')
                    pts = box.get('points', [])
                    
                    data_rows.append({
                        "ID": page_id,
                        "Image box": str(pts),
                        "Text": txt
                    })
                    
            except Exception as e:
                continue

        if data_rows:
            df = pd.DataFrame(data_rows)
            df = df[['ID', 'Image box', 'Text']]
            df.to_excel(output_file, index=False)
            print(f"THANH CONG! Da tao file: {output_file}")
        else:
            print("Khong co du lieu de xuat.")

    except FileNotFoundError:
        print(f"LOI: Khong tim thay file {input_file}")

if __name__ == "__main__":
    convert_label_to_excel("Label.txt", "output.xlsx")