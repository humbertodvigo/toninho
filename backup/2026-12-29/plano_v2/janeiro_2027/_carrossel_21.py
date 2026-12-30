import sys, os
sys.path.insert(0, '/workspace/plano_v2/janeiro_2027')
import _arte_base as A
from PIL import Image
BI = '/workspace/banco_imagens'
OUT = '/workspace/plano_v2/janeiro_2027/2027-01-21'
os.makedirs(OUT, exist_ok=True)

def pagina(nome, fotos, kicker, head, sub, foot, credito, modo='contain', fundo=(255, 255, 255), head_size=56):
    A.arte(f'{OUT}/{nome}', fotos, kicker, head, sub, foot, credito, modo=modo, fundo=fundo, head_size=head_size)

pagina('01_capa', f'{BI}/clientes/wizard-by-pearson/case-wizard.webp', 'LOJAS CORPORATIVAS', 'Quatro lojas.\nUm produto\nlidera: a camiseta.', 'PSG Academy, Rede Ancora,\nWizard by Pearson e\nGrupo Trigo.', 'Lojas corporativas T&M', 'Foto: produtos da loja Wizard by Pearson')
pagina('02_psg', f'{BI}/clientes/psg-academy-brasil/case-psg.webp', 'PSG ACADEMY', 'Loja oficial\nda PSG Academy', 'Loja online para alunos\ne famílias, com a coleção\nda marca.', 'Loja corporativa T&M', 'Foto: produtos PSG Academy')
pagina('03_rede_ancora', [f'{BI}/padronizaredeancora/camisetas/camiseta-unissex-manga-curta-marinho-1.jpg', f'{BI}/padronizaredeancora/camisetas/camiseta-unissex-manga-longa-marinho-1.jpg'], 'REDE ANCORA', 'Loja oficial\nda Rede Ancora', 'Uniformes e brindes da rede\nem um portal com a\nmarca da Ancora.', 'Portal de compras T&M', 'Foto: camisetas Rede Ancora')
pagina('04_wizard', f'{BI}/clientes/wizard-by-pearson/case-wizard.webp', 'WIZARD BY PEARSON', 'Loja oficial\nda Wizard.', 'Camisetas, polos, jaquetas\ne acessórios com a\nmarca da rede.', 'Portal de compras T&M', 'Foto: produtos Wizard by Pearson')
pagina('05_trigo', '/workspace/plano_v2/agradecimento_2026/fotos_ig/10_grupo_trigo_conexao_2026_spoleto.jpg', 'GRUPO TRIGO', 'Loja do\nGrupo Trigo.', 'Coleções de Spoleto,\nChina in Box, Casa do Pão\nde Queijo, Gendai e Koni.', 'Loja corporativa T&M', 'Imagem: @temgrupo', modo='contain', fundo=(250, 46, 28))
pagina('06_camiseta', [f'{BI}/lojadawizard/camisetas/camiseta-wizard-profissional-azul-marinho-1.jpg', f'{BI}/padronizaredeancora/camisetas/camiseta-unissex-manga-curta-marinho-1.jpg'], 'O PRODUTO QUE MAIS VENDE', 'Nas lojas\ncorporativas,\na camiseta lidera.', 'É a peça que o time\nmais compra, em todas\nessas lojas.', 'Lojas corporativas T&M', 'Foto: camisetas de lojas corporativas T&M')
nomes = ['01_capa', '02_psg', '03_rede_ancora', '04_wizard', '05_trigo', '06_camiseta']
ims = [Image.open(f'{OUT}/{n}.png').convert('RGB') for n in nomes]
ims[0].save(f'{OUT}/carrossel_lojas_corporativas.pdf', save_all=True, append_images=ims[1:], resolution=300)
W, H = ims[0].size
s = Image.new('RGB', (W, H * 3 // 2), 'white')
for i, im in enumerate(ims):
    s.paste(im.resize((W // 2, H // 2)), ((i % 2) * (W // 2), (i // 2) * (H // 2)))
s.save(f'{OUT}/_contato_carrossel.png')
