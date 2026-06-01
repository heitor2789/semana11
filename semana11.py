
#REGISTRO DA SEMANA-11
#feature flags
habilitar_cupom_deseconto = False
habilitar_pagamento_pix= False

def renderizar_tela_de_pagamebto():

    #campo de cupom
    if habilitar_cupom_desconto:
        print("Mostrar compo: cupom de descunto")


        # forma de pagamento
        if habilitar_pagamento_pix:
             print("Mostrar botão: pagar com  pix")
         else:
             print("mostrar botão: pagar com cartão")


renderizar_tela_de_pagamento()
        
                   
