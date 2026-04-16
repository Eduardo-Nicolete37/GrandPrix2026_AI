<div align="center">
  <h1>Better Call Devs</h1>
  <p><b>Solução de Anonimização e Segurança para Wearables em Ambientes Industriais</b></p>
  <p><i>Projeto desenvolvido para o Desafio de Inovação Petrobras 2026</i></p>
</div>

<hr>

<h2>Sobre o Projeto</h2>
<p>
  Este repositório contém o código-fonte do <b>Módulo de Visão Computacional</b> projetado para garantir a segurança da informação no uso de óculos de Realidade Aumentada (AR). 
  A solução foca em processar a imagem na borda (<i>Edge Computing</i>), garantindo que dados sensíveis nunca saiam do dispositivo sem proteção.
</p>

<h2>Pilares da Arquitetura</h2>
<table border="1">
  <tr>
    <td><b>Conceito</b></td>
    <td><b>Aplicação no Projeto</b></td>
  </tr>
  <tr>
    <td><b>Zero Trust (ZTA)</b></td>
    <td>Nenhum acesso é confiado por padrão, exigindo validação contínua do hardware e usuário.</td>
  </tr>
  <tr>
    <td><b>Edge Computing</b></td>
    <td>A IA processa o desfoque (blur) localmente para evitar vazamento de dados em nuvem.</td>
  </tr>
  <tr>
    <td><b>LGPD Compliance</b></td>
    <td>Uso de IA para anonimização facial e de terceiros em tempo real.</td>
  </tr>
  <tr>
    <td><b>AIR (Autenticação Intermitente)</b></td>
    <td>Verificação biométrica randômica para garantir que o operador autorizado é quem usa o óculos.</td>
  </tr>
</table>

<h2>O Software</h2>
<p>
  O script utiliza o modelo <b>YOLOv26 Extra Large</b> para detecção de alta precisão. Ele identifica pessoas e objetos sensíveis e aplica um desfoque imediato antes da exibição ou gravação.
</p>

<h3>Como configurar</h3>
<p>Instale as dependências necessárias através do terminal:</p>
<pre>
pip install ultralytics opencv-python
</pre>

<h3>Exemplo de Execução</h3>
<p>O código principal processa o vídeo e gera um arquivo de saída protegido:</p>
<pre>
python main.py
</pre>

<h2>Funcionalidades de IA Implementadas</h2>
<ul>
  <li><b>Blur Dinâmico:</b> Identificação e ocultação de rostos (<i>person</i>) com <code>blur_ratio = 50</code>.</li>
  <li><b>Detecção de Proximidade:</b> Lógica preparada para detectar telas a 5m e bloquear a função de gravação.</li>
  <li><b>Gestão via MDM:</b> O software permite o <i>Remote Wipe</i> (limpeza remota) em caso de perda do dispositivo.</li>
</ul>

<hr>

<div align="center">
  <p><b>Desenvolvido por Better Call Devs</b></p>
  <p>Grand Prix de Inovação 2026 | Foco em Cibersegurança e IA</p>
</div>
