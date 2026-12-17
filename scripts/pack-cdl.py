"""Generate the offline workshop kit from the participant guide. Run from the repo root."""
import re
from html import unescape
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path('public/cdl')
page = (root / 'index.html').read_text(encoding='utf-8')
records = re.findall(r'<pre data-file="([^"]+)">([^<]+)</pre>', page)
prompts = re.findall(r'<p class="prompt">([^<]+)</p>', page)
assert len(records) == len(prompts) == 6
files = {name: unescape(text) for name, text in records}
files.update({
    '00-leia-primeiro.txt': """Oficina CDL Jovem BH · Segundo cérebro para empresas
Faça uma cópia privada desta pasta e trabalhe só com dados fictícios.
Abra https://bernardogontijo.com/cdl/ ou leia instrucoes.txt sem internet.
1. Adapte 01-contexto.txt e 02-permissoes.txt.
2. Leia entrada/pedido-01.txt. Revise a proposta D-001. Anote a decisão, a data e quem revisou.
3. Só use uma versão aprovada na tarefa T-001. Se rejeitar, pare. Não envie mensagens.
4. Cole o contexto, permissões, decisão aprovada, T-001 e P-001. Teste os dois casos do processo e confira a atualização das tarefas. Combine a revisão R-001.
Para criar outro registro, copie o modelo em branco na mesma pasta, dê um novo código e mantenha o antigo. O agente só conhece o texto que você compartilhar. Não coloque segredos, documentos reais nem mensagens de clientes neste treino.""",
    'entrada/pedido-01.txt': 'Pedido fictício · Conseguem concluir na próxima semana?',
    'instrucoes.txt': '\n\n'.join(f'{i:02d}. {unescape(p)}' for i, p in enumerate(prompts, 1)),
    'decisoes/modelo.txt': 'ID e data:\nEstado: proposta\nRegra:\nMotivo:\nFonte e versão:\nExceção:\nQuem decide:\nSubstitui:\nRegistro de aprovação:',
    'tarefas/modelo.txt': 'ID:\nOrigem:\nDecisão aplicável:\nResponsável:\nEstado:\nPendência:\nPróxima ação e prazo:\nHistórico:\nProva de conclusão:',
    'processos/modelo.txt': 'ID:\nInício:\nFontes:\nPassos:\nLimites:\nQuem revisa:\nTeste comum:\nTeste de exceção:\nResultado esperado:',
    'rotinas/modelo.txt': 'ID:\nFrequência:\nResponsável:\nFonte:\nEntrega:\nQuando parar:\nMétrica:\nPróxima revisão:',
})
with ZipFile(root / 'segundo-cerebro.zip', 'w') as archive:
    for name, body in sorted(files.items()):
        archive.writestr(ZipInfo('Segundo-Cerebro/' + name), (body + '\n').encode(), ZIP_DEFLATED)
