"""Merge per-program GitGalaxy master.db files into one DB holding file_data, function_data, fcall_data (ids offset),
so tools/sym_files.py (written for one combined scan) can run on per-program scans. Merging the two per-program
scans of the mirror gives byte-identical sym_files.py output to the old combined scan (scan23).
usage: python3 -I tools/combine_dbs.py OUT.db scan_Comanche055/*master.db scan_Luminary099/*master.db"""
import sqlite3, sys
out = sqlite3.connect(sys.argv[1])
FILE_COLS = 'id, file_path'; FN_COLS = 'id, file_id, func_name, loc, start_line'
out.executescript('drop table if exists file_data; drop table if exists function_data; drop table if exists fcall_data;'
                  'create table file_data(id integer primary key, file_path text);'
                  'create table function_data(id integer primary key, file_id int, func_name text, loc int, start_line int);'
                  'create table fcall_data(src_file_id int, src_func_id int, callee text, kind text, dst_file_id int, dst_func_id int);')
fo = uo = 0
for p in sys.argv[2:]:
    db = sqlite3.connect(f'file:{p}?mode=ro', uri=True)
    F = db.execute(f'select {FILE_COLS} from file_data').fetchall(); U = db.execute(f'select {FN_COLS} from function_data').fetchall()
    out.executemany('insert into file_data values (?,?)', [(i + fo, fp) for i, fp in F])
    out.executemany('insert into function_data values (?,?,?,?,?)', [(i + uo, f + fo, n, l, s) for i, f, n, l, s in U])
    o = lambda x, k: None if x is None else x + k
    out.executemany('insert into fcall_data values (?,?,?,?,?,?)',
                    [(o(a, fo), o(b, uo), c, k, o(d, fo), o(e, uo)) for a, b, c, k, d, e in
                     db.execute('select src_file_id, src_func_id, callee, kind, dst_file_id, dst_func_id from fcall_data')])
    fo += max(i for i, _ in F) + 1; uo += max(i for i, *_ in U) + 1
out.commit(); print('wrote', sys.argv[1])
