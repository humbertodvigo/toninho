import sys
sys.path.insert(0, '/workspace/plano_v2/janeiro_2027')
from _arte_base import arte
ST = '/workspace/plano_v2/janeiro_2027/_site'
BI = '/workspace/banco_imagens'
AG = '/workspace/plano_v2/agradecimento_2026'

arte('2027-01-08/arte_post', f'{ST}/tp_home_crop.png', 'NOVO SITE', 'O site da T&M\nPersonalizados\nestá de cara nova.', 'Terceirão, faculdade, estampas\ne o que as turmas falam\nda gente, tudo em um lugar.', 'tempersonalizados.com.br', 'Imagem: tempersonalizados.com.br', modo='altura', fundo=(255,255,255), anchor='left')

arte('2027-01-14/capa_video', '2027-01-14/foto_trigo_produtos_china.jpg', 'CONEXÃO TRIGO 2026', 'Uma coleção para\ncada marca do\nGrupo Trigo.', 'Spoleto, China in Box,\nCasa do Pão de Queijo,\nGendai e Koni: cada marca\ncom a sua coleção na\nloja oficial do evento.', 'Loja oficial de evento T&M', 'Imagem: @temgrupo', modo='cover', play=True, head_size=54)

arte('2027-01-28/arte_post', '/workspace/plano_v2/entrega_individual/foto_kit_origem.png', 'ENVIO PESSOA A PESSOA', 'Um kit por pessoa.\nUm endereço\npor pessoa.', 'O kit sai da T&M e chega\ndireto na casa de cada\ncolaborador, onde ele estiver.', 'Estoque e envio T&M', 'Foto ilustrativa: kit produzido pela T&M', modo='contain')
