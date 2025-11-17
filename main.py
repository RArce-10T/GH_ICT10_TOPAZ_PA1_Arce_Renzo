# Working with sets
from pyscript import display

GLEECLUB = {'Carl', 'Jalainie', 'Skyler', 'Sang'} # specifying sets
SS = {'Carl', 'AJ', 'Miguel'}

# checking Carl in both clubs
check_GLEECLUB=('Carl') in GLEECLUB # checking carl in gleeclub
check_SS=('Carl') in SS  # checking carl in ss

check_GLEECLUB=('Carl') in SS  # checking carl in ss

check_GLEECLUB2=('Skyler') in GLEECLUB  # checking skyler in gleeclub

check_SS2=('Miguel') in SS  # checking Miguel in SS

check_SS3=('AJ') in SS  # checking AJ in SS
display(GLEECLUB, target='output')
display(SS, target='output')
display((GLEECLUB & SS), target='output')
display(check_GLEECLUB, target='output')
display(check_SS, target='output')
display(check_GLEECLUB2, target='output')
display(check_SS2, target='output')
