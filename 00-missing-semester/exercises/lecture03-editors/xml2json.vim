
call feedkeys("ggdd", 'tx')        " drop <people>
call feedkeys("Gdd", 'tx')         " drop </people>
" macro e: format one <name>/<email> line into "key": "value" ,
" (recording executes it on person 1's name line, so finish person 1 by hand)
call feedkeys("2Gqe^r\"f>s\": \"\<Esc>f<C\" ,\<Esc>q", 'tx')
call feedkeys("3G@e", 'tx')        " person 1 email
call feedkeys("ggS{\<Esc>", 'tx')
call feedkeys("4GS},\<Esc>", 'tx')
" macro p: format a whole person (recorded on person 2)
call feedkeys("5GqpS{\<Esc>j@ej@ejS},\<Esc>q", 'tx')
" macro q: format person + move to next (recorded on person 3)
call feedkeys("jqq@pjq", 'tx')
call feedkeys("999@q", 'tx')       " replay until error/end
wq
