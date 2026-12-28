# Tạo glb-manifest.json: danh sách mọi file .glb trong thư mục chứa circuit-board.html
# và trong thư mục con models/. GitHub Pages không tự liệt kê thư mục, nên cần file này.
# Chạy mỗi khi thêm/bớt file .glb:  python3 make_manifest.py
import json, os

here = os.path.dirname(os.path.abspath(__file__))
found = []
for folder in ['.', 'models']:
    path = os.path.join(here, folder)
    if not os.path.isdir(path):
        continue
    for name in sorted(os.listdir(path)):
        if name.lower().endswith('.glb'):
            rel = name if folder == '.' else folder + '/' + name
            found.append(rel.replace(os.sep, '/'))

with open(os.path.join(here, 'glb-manifest.json'), 'w', encoding='utf-8') as f:
    json.dump(found, f, ensure_ascii=False, indent=2)
print(f'Đã ghi {len(found)} file vào glb-manifest.json:')
for x in found:
    print('  ', x)
