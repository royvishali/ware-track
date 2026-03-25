import json

def get_position(item):
    # Retrieve Transform -> Position (ks -> p)
    # or Anchor Point (ks -> a)
    if not isinstance(item, dict): return None
    
    it = item.get('it', [])
    for child in it:
        if child.get('ty') == 'tr': # Transform
            p = child.get('p', {}).get('k')
            if isinstance(p, list) and len(p) >= 2 and isinstance(p[0], (int, float)):
                return p[:2] # [x, y]
            # Handle keyframes if needed, but let's check static first
            if isinstance(p, list) and len(p) > 0 and isinstance(p[0], dict):
                 # Just take first keyframe start value
                 s = p[0].get('s')
                 if s and len(s) >= 2: return s[:2]
    return None

try:
    with open('app/src/components/welcome.json', encoding='utf-8') as f:
        data = json.load(f)
        
    layer0 = data['layers'][0]
    shapes = layer0.get('shapes', [])
    
    with open('layer0_positions.txt', 'w', encoding='utf-8') as out:
        out.write(f"Layer 0 shapes ({len(shapes)}):\n")
        
        for i, s in enumerate(shapes):
            pos = get_position(s)
            pos_str = f"Pos={pos}" if pos else "Pos=None"
            out.write(f"{i}: {pos_str}\n")
            
    print("Done")
            
except Exception as e:
    print(f"Error: {e}")
