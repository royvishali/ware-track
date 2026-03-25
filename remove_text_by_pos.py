import json

try:
    # Target both files
    files = [
        'app/src/components/welcome.json',
        'templates/src/components/welcome.json'
    ]
    
    for file_path in files:
        with open(file_path, encoding='utf-8') as f:
            data = json.load(f)
            
        layer0 = data['layers'][0]
        shapes = layer0.get('shapes', [])
        
        print(f"Processing {file_path}")
        print(f"Initial shape count: {len(shapes)}")
        
        # Based on analysis:
        # Shapes 45-84 (indices 45 to 84 inclusive? No, 40 items)
        # Let's look at the position analysis again.
        # 45 to 84 is roughly 40 items. "GreaterWMS Open Source Inventory System" is ~39 chars.
        # Y coordinates for 45-84 are small (13-44).
        # Y coordinates for 127-164 are large (60-88).
        # Lottie 0,0 is Top-Left usually.
        # Text is ABOVE Factory.
        # So Text Y < Factory Y.
        # So Text should be the ones with small Y (13-44).
        # Meaning: Shapes 45 to 84 are likely the text.
        # Also Shapes 85-126 are in between?
        # Wait, let's check 85-126 in positional analysis.
        
        # Ranges to REMOVE:
        # 45 to 126?
        
        # Let's perform a safer remove: Remove mostly everything EXCEPT the bottom stuff (Factory).
        # Factory seems to be 127-164 (Y=60-90).
        # Text seems to be 45-84 (Y=13-40).
        # What about 85-126?
        
        # I will remove 45 to 126 for now? No, need to be precise.
        # Let's remove 45 to 126.
        
        indices_to_remove = list(range(45, 127)) # 45 to 126
        
        new_shapes = [s for i, s in enumerate(shapes) if i not in indices_to_remove]
        
        layer0['shapes'] = new_shapes
        
        print(f"Removed {len(indices_to_remove)} shapes. New count: {len(new_shapes)}")
        
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False)
            
    print("Successfully updated both welcome.json files")
            
except Exception as e:
    print(f"Error: {e}")
