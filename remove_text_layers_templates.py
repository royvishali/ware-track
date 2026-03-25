import json

try:
    file_path = 'templates/src/components/welcome.json'
    with open(file_path, encoding='utf-8') as f:
        data = json.load(f)
        
    layers = data.get('layers', [])
    print(f"Initial layer count: {len(layers)}")
    
    # Remove layers by name based on previous analysis
    # Layer 2: "Layer 6 Outlines"
    # Layer 19: "Layer 1 Outlines"
    
    new_layers = [
        l for l in layers 
        if l.get('nm') != "Layer 6 Outlines" and l.get('nm') != "Layer 1 Outlines"
    ]
    
    data['layers'] = new_layers
    
    print(f"Removed layers. New layer count: {len(new_layers)}")
    
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False)
        
    print("Successfully updated welcome.json")
            
except Exception as e:
    print(f"Error: {e}")
