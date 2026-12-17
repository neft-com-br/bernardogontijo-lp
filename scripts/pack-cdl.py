"""Build the private Drive folder template from the public workshop guide."""
import re
from html import unescape
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path('public/cdl')
page = (root / 'index.html').read_text(encoding='utf-8')
records = re.findall(r'<pre data-file="([^"]+)">([^<]+)</pre>', page)
prompts = [unescape(body) for body in re.findall(r'<p class="prompt">([^<]+)</p>', page)]
rules, = re.findall(r'<pre id="rules">([^<]+)</pre>', page)
steps = ['Google Drive', 'Contexto', 'Permissões', 'Decisões', 'Tarefas', 'Processos', 'Cadência']
assert len(records) == 6 and len(prompts) == len(steps)
files = {name: unescape(text) for name, text in records}
files.update({
    '00-leia-primeiro.txt': unescape(rules),
    'entrada/pedido-01.txt': 'Pedido fictício:\nOrigem:\nInformações disponíveis:\nO que falta confirmar:',
    'instrucoes.txt': """OFICINA CDL · https://bernardogontijo.com/cdl/
Extraia o ZIP e envie a pasta Segundo-Cerebro para o seu Google Drive privado. Conecte o Drive ao agente com o acesso mínimo necessário. Se o acesso for amplo demais, use o modo manual. Sem integração, copie as regras e os arquivos pedidos na conversa e salve o resultado no Drive.
Cole uma instrução por vez. Responda com dados fictícios. Revise e confira cada registro. Use os modelos em branco para a primeira rodada. Depois, use o próximo número de cada pasta para um registro novo. Preserve o mesmo código ao acrescentar uma versão. Faça a revisão da decisão em dupla. Sem aprovação registrada e vigente, pare.
Antes da etapa 04, preencha o pedido em entrada/. Na 05, crie e revise o processo. Em outra conversa, repita a instrução para testar dois casos novos. Anote as expectativas fora da pasta e só compare no final. Se um falhar, corrija e revise a versão e repita os dois em outra conversa. Só avance quando ambos passarem. Na 06, mostre a pasta à dupla no seu aparelho.

""" + '\n\n'.join(
        f'{i:02d} · {label}\n{prompt}'
        for i, (label, prompt) in enumerate(zip(steps, prompts, strict=True))
    ),
})
assert len(files) == 9
with ZipFile(root / 'segundo-cerebro.zip', 'w') as archive:
    for name, body in sorted(files.items()):
        archive.writestr(ZipInfo('Segundo-Cerebro/' + name), (body + '\n').encode(), ZIP_DEFLATED)
