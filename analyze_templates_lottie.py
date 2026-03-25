import json

try:
    file_path = 'templates/src/components/welcome.json'
    with open(file_path, encoding='utf-8') as f:
        data = json.load(f)
        
    layers = data.get('layers', [])
    print(f"Total layers: {len(layers)}")
    
    # Check Layer 2 and 19
    if len(layers) > 19:
        l2 = layers[2]
        l19 = layers[19]
        print(f"Layer 2: {l2.get('nm')} (Shapes: {len(l2.get('shapes', []))})")
        print(f"Layer 19: {l19.get('nm')} (Shapes: {len(l19.get('shapes', []))})")
            
except Exception as e:
    print(f"Error: {e}")
