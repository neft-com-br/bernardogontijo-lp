"""Build the private Drive folder template from the archived second-brain guide."""
import re
from html import unescape
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path('archive/cdl')
page = (root / 'index.html').read_text(encoding='utf-8')
records = re.findall(r'<pre data-file="([^"]+)">([^<]+)</pre>', page)
prompts = [unescape(body) for body in re.findall(r'<p class="prompt">([^<]+)</p>', page)]
rules, = re.findall(r'<pre id="rules">([^<]+)</pre>', page)
steps = ['Google Drive', 'Contexto', 'Permissões', 'Decisões', 'Tarefas', 'Processos', 'Rotinas', 'Dia a dia']
assert len(records) == 6 and len(prompts) == len(steps)
policy = prompts[steps.index('Dia a dia')]
assert policy.startswith('## Registro obrigatório de tarefas')
files = {name: unescape(text) for name, text in records}
files.update({
    '00-leia-primeiro.txt': unescape(rules),
    'SOUL.md': policy,
    'instrucoes.txt': """SEGUNDO CÉREBRO · PROMPTS
Envie a pasta Segundo-Cerebro para o seu Google Drive e mantenha o acesso restrito à sua conta. Conecte o Drive ao agente com o acesso mínimo necessário. Sem integração, cole na conversa as regras e os arquivos pedidos e salve o resultado no Drive.
Para montar a pasta, cole um prompt por vez, de 00 a 06, e responda com o seu trabalho real. Na 05, depois de salvar o processo, abra outra conversa e cole o prompt 05 de novo para testar dois casos reais, um comum e uma exceção; só siga para a 06 com os dois aprovados. Revise cada registro antes de autorizar a gravação. Os modelos 001 servem para o primeiro registro de cada pasta; depois, use o próximo número. Cada tarefa fica em um arquivo só, com o pedido original e todo o histórico.
Se já usa a pasta, faça uma cópia de segurança e incorpore as mudanças de SOUL.md e 00-leia-primeiro.txt sem apagar regras locais ou registros. Use os novos prompts. Antes de abrir a primeira tarefa na etapa 04, instale o texto de SOUL.md (prompt 07) nas instruções permanentes do agente. Preserve as regras existentes. Apenas guardar a cópia no Drive não a ativa. Se não houver instruções fixas, cole o texto ao iniciar cada conversa.

""" + '\n\n'.join(
        f'{i:02d} · {label}\n{prompt}'
        for i, (label, prompt) in enumerate(zip(steps, prompts, strict=True))
    ),
})
assert len(files) == 9
(root / 'SOUL.md').write_bytes((policy + '\n').encode())
with ZipFile(root / 'segundo-cerebro.zip', 'w') as archive:
    for name, body in sorted(files.items()):
        archive.writestr(ZipInfo('Segundo-Cerebro/' + name), (body + '\n').encode(), ZIP_DEFLATED)
