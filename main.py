import os, json
number, rows=json.load(open(os.environ.get('MAKEFUN_INPUT_DIR')+'/'+os.listdir(os.environ.get('MAKEFUN_INPUT_DIR'))[0])).values();
number, rows=zip(*[row for row in zip(number, rows) if sorted(rows)[len(rows)>>1]<row[1]*2]);
w=len(rows)>>2;
json.dump(dict(label='insufficient_data no_change spike_recovery step_stable sustained_rise'.split()[(1+(sum(rows[w:][w:][w:][:w])>1.2*sum(rows[w:][:w]))+(sum(rows[w:][w:][w:][:w])>1.2*sum(rows[w:][:w]))+(sum(rows[w:][w:][w:][:w])>1.2*sum(rows[w:][w:][:w]))+(sum(rows[w:][w:][:w])>1.2*sum(rows[w:][w:][w:][:w])))*(w>7)], onset_time=[None, number[sum(row*w<1.2*sum(rows[w:][:w]) for row in rows)-1]][(1+(sum(rows[w:][w:][w:][:w])>1.2*sum(rows[w:][:w]))+(sum(rows[w:][w:][w:][:w])>1.2*sum(rows[w:][:w]))+(sum(rows[w:][w:][w:][:w])>1.2*sum(rows[w:][w:][:w]))+(sum(rows[w:][w:][:w])>1.2*sum(rows[w:][w:][w:][:w])))*(w>7)>1]), open(os.environ.get('MAKEFUN_OUTPUT_DIR')+'/'+os.listdir(os.environ.get('MAKEFUN_INPUT_DIR'))[0][:-2]+'out', 'w'))
