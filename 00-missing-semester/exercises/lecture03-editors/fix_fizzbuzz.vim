
set noautoindent nosmartindent nocindent
call feedkeys("ggOimport sys\<Esc>", 'tx')                       " o/O insert line above: import
call feedkeys(":%s/range(limit)/range(1, limit + 1)/\<CR>", 'tx') " start at 1, inclusive
call feedkeys("4G6dd", 'tx')                                      " delete broken if-chain (count+verb)
call feedkeys("3Go        if i % 15 == 0:\<CR>            print('fizzbuzz')\<CR>        elif i % 3 == 0:\<CR>            print('fizz')\<CR>        elif i % 5 == 0:\<CR>            print('buzz')\<CR>        else:\<CR>            print(i)\<Esc>", 'tx')
call feedkeys(":%s/fizz_buzz(10)/fizz_buzz(int(sys.argv[1]))/\<CR>", 'tx')  " CLI arg, not hard-coded
call feedkeys("gg=G", 'tx')                                      " reindent whole file
call feedkeys("Go\<CR>if __name__ == '__main__':\<CR>    main()\<Esc>", 'tx') " actually call main
wq
