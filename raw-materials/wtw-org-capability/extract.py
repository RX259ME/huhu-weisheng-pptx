"""提取 PPTX 每页结构化信息：标题、正文、版式、形状类型、位置"""
from pptx import Presentation
from pptx.util import Emu

p = Presentation('source.pptx')
SW = p.slide_width / 914400
SH = p.slide_height / 914400

shape_type_names = {
    1: 'AutoShape', 3: 'Chart', 13: 'Picture', 17: 'TextBox', 19: 'Table',
    6: 'Group', 9: 'Connector', 14: 'Placeholder', 7: 'Embedded', 0: 'Unknown'
}

def emu_to_inch(emu):
    return round(emu / 914400, 2) if emu else 0

def walk_shape(shape, depth=0):
    items = []
    try:
        st = shape.shape_type
        st_name = shape_type_names.get(st, f'Type{st}')
    except:
        st_name = 'Unknown'
    info = {
        'type': st_name,
        'name': shape.name,
        'pos': (emu_to_inch(shape.left), emu_to_inch(shape.top)),
        'size': (emu_to_inch(shape.width), emu_to_inch(shape.height)),
        'text': '',
    }
    if shape.has_text_frame:
        texts = []
        for para in shape.text_frame.paragraphs:
            line = ''.join(run.text for run in para.runs)
            if line.strip():
                texts.append(line)
        info['text'] = ' / '.join(texts)
    if shape.shape_type == 6:  # group
        info['type'] = 'Group'
        for sub in shape.shapes:
            items.extend(walk_shape(sub, depth+1))
    items.append(info)
    return items

for idx, slide in enumerate(p.slides, 1):
    print(f'\n========== Slide {idx} ==========')
    layout_name = slide.slide_layout.name
    print(f'Layout: {layout_name}')
    all_shapes = []
    for shape in slide.shapes:
        all_shapes.extend(walk_shape(shape))
    # Sort by top, left
    all_shapes.sort(key=lambda x: (x['pos'][1], x['pos'][0]))
    for s in all_shapes:
        if s['text'] or s['type'] in ('Picture', 'Chart', 'Table'):
            x, y = s['pos']
            w, h = s['size']
            text = s['text'][:200] if s['text'] else f'[{s["type"]}]'
            print(f'  [{s["type"]:12s}] @({x:5.2f},{y:5.2f}) {w:5.2f}x{h:5.2f}  | {text}')
