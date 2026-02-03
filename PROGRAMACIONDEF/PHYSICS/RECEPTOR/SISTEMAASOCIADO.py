def SISTEMAASOCIADO(numero):
  listadivisores=[
    403291461126605635584000000,  # 26!
    15511210043330985984000000,   # 25!
    620448401733239439360000,     # 24!
    25852016738884976640000,      # 23!
    1124000727777607680000,       # 22!
    51090942171709440000,         # 21!
    2432902008176640000,          # 20!
    121645100408832000,           # 19!
    6402373705728000,             # 18!
    355687428096000,              # 17!
    20922789888000,               # 16!
    1307674368000,                # 15!
    87178291200,                  # 14!
    6227020800,                   # 13!
    479001600,                     # 12!
    39916800,                      # 11!
    3628800,                       # 10!
    362880,                        # 9!
    40320,                         # 8!
    5040,                          # 7!
    720,                           # 6!
    120,                           # 5!
    24,                            # 4!
    6,                             # 3!
    2,                             # 2!
    1,                             # 1!
    1                              # 0!
]
  LISTADENOTASLINEAL=['Sol3↓', 'Sol3', 'Sol3↑','La3↓', 'La3', 'La3↑','Do4↓', 'Do4', 'Do4↑',"Re4↓", 'Re4', 'Re4↑','Mi4↓', 'Mi4', 'Mi4↑','Sol4↓', 'Sol4', 'Sol4↑','La4↓', 'La4', 'La4↑','Do5↓', 'Do5', 'Do5↑','Re5↓', 'Re5', 'Re5↑']
  LETRASQUEEXISTEN2= [' ', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K',  'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
  resto=numero
  SISTEMA={}
  ORDENSISTEMA=[]
  for i in range(0,27):
    ORDENSISTEMA+=[LETRASQUEEXISTEN2[resto//listadivisores[i]]]
    del LETRASQUEEXISTEN2[resto//listadivisores[i]]
    resto=resto%listadivisores[i]
  for i in range(0,27):
   SISTEMA[ORDENSISTEMA[i]]=LISTADENOTASLINEAL[i]
  return SISTEMA