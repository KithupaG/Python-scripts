import os
from datetime import datetime, timezone

os.chdir('Users/kithupag.ou/Desktop/')

file_path = os.path.join(os.environ.get('USERPROFILE', ''), 'Desktop', 'test.txt')
print(file_path)