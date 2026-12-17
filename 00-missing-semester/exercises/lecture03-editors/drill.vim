
call feedkeys("ggciwTHE\<Esc>", 'tx')          " w motion + ciw change inner word
call feedkeys("2G0dw", 'tx')                     " dw delete word -> 'me please now'
call feedkeys("3Gf(ci(x, y\<Esc>", 'tx')        " f( find + ci( change inside parens
call feedkeys("3Gf'da'", 'tx')                  " da' delete around quotes
call feedkeys("4Gyy5Gp", 'tx')                  " yy yank line, p paste below line5
call feedkeys("u", 'tx')                        " undo the paste
call feedkeys("\<C-r>", 'tx')                   " redo it
call feedkeys(":%s/stays/STAYS/g\<CR>", 'tx')   " search & replace global
call feedkeys("ggqaA!\<Esc>jq", 'tx')          " record macro a: append ! ; replay on next line with @a below
call feedkeys("@a", 'tx')
wq
