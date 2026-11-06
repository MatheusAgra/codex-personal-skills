# Produção 2D por código

Ler antes de implementar personagens, movimentos ou produção de quadros. Este documento define decisões e verificações; não fornece uma biblioteca instalada nem um programa de produção já testado.

## Base de desenho e organização

Escolher o ambiente depois de conferir o que está disponível e o acabamento necessário. SVG (desenho descrito por formas e curvas) favorece partes editáveis e traços limpos. Canvas (superfície de desenho controlada por código) permite combinar formas, imagens e efeitos. Python pode calcular e salvar uma sequência de imagens, desde que as bibliotecas de desenho, texto e vídeo necessárias estejam disponíveis. Consultar a documentação atual ao usar funções de uma biblioteca; não inventar comandos.

O requisito é controlar cada quadro pelo tempo e preservar materiais editáveis. Não há obrigação de instalar uma ferramenta específica. Uma ferramenta já usada no projeto tem preferência quando atende ao resultado.

Estrutura sugerida, adaptável ao ambiente:

```text
work/episodio/
  project.json
  assets/
    characters/
    backgrounds/
    props/
    fonts/
  audio/
  scenes/
  src/
    characters/
    motions/
    composition/
  build/
outputs/
```

Guardar em `project.json` formato, duração, fontes e escolhas visuais. Descrever em `scenes/` os tempos, referências a materiais e ações, sem misturar toda a lógica dos personagens com o texto da narração. Salvar o vídeo final e o pacote editável nos locais de entrega definidos pelo usuário; `work/` e `outputs/` são uma convenção do ambiente desta conversa.

## Personagem articulado e transformações

Cada parte deve ter identificação, desenho, ponto de rotação, encaixe na parte acima e ordem de desenho. A hierarquia pode ser:

```text
personagem
  tronco
    cabeca
      olhos
      sobrancelhas
      boca
    braco_esquerdo
      antebraco_esquerdo
        mao_esquerda
          objeto_segurado
    braco_direito
  coxa_esquerda
    perna_esquerda
      pe_esquerdo
  coxa_direita
    perna_direita
      pe_direito
```

Posições dos filhos são relativas aos encaixes, não posições independentes na imagem final. Aplicar escala, rotação e deslocamento em uma ordem definida e consistente com a biblioteca usada. Se usar matrizes, conferir a convenção de multiplicação: a posição final combina o movimento da parte acima com a transformação local em torno do ponto de rotação. Não reaplicar um deslocamento já herdado.

Testar pelo menos uma dobra grande e uma inclinação do corpo antes de construir várias ações. A mão deve continuar no antebraço e o braço no ombro. Espelhar um personagem exige espelhar os encaixes e a direção do olhar; textos, acessórios assimétricos e lateralidade podem exigir desenho próprio.

Manter área desenhada além das junções para ocultar espaços durante a rotação. Usar recortes visuais ou desenhos alternativos quando um braço passar à frente do tronco ou atrás dele. Conferir bordas transparentes em fundo claro e escuro para detectar contornos indevidos.

## Vistas, poses e expressões

Preparar somente as vistas necessárias ao episódio: frente, lado ou uma posição intermediária conforme a ação. Uma vista pode compartilhar materiais, mas precisa preservar roupa, proporção e características do personagem.

Definir poses por valores nomeados das partes. Separar pose do corpo e expressão do rosto. Movimentos de corpo inteiro definem a base; um gesto específico altera as partes necessárias; o rosto controla olhar, sobrancelha e boca. Estabelecer uma prioridade quando duas ações tentarem controlar a mesma parte.

Expressões devem transmitir intenção no tamanho de celular. Coordenar olhos, sobrancelhas e boca, com pequenas diferenças de tempo quando ajudarem a atuação. Piscar precisa fechar e abrir as pálpebras; mover uma pupila para fora do olho é erro. Contar com variações de mãos para segurar, apontar ou apoiar.

Trocar de pose durante um corte ou construir uma passagem que preserve a continuidade. Em giros grandes, usar desenho específico; inclinar o desenho frontal não equivale a virar o personagem de lado.

## Tempo, movimentos e repetibilidade

Representar cenas por intervalos com início incluído e fim excluído: `[inicio, fim)`. Converter a linha do tempo para índices inteiros de quadro uma vez, evitando arredondamentos diferentes em cenas vizinhas. O número de quadros de entrega precisa cobrir a duração real do áudio e a margem final escolhida.

Calcular o tempo global a partir do índice do quadro e o tempo local a partir do início da cena. A função de desenho recebe esses tempos e os dados da cena. Produzir o quadro 300 isoladamente deve dar o mesmo resultado que produzi-lo depois dos quadros anteriores.

Para passar entre valores de uma pose, calcular o progresso entre o início e o fim da ação e limitar esse progresso ao intervalo de zero a um. Usar uma curva de aceleração e desaceleração quando ela combinar com o gesto. Uma passagem muito suave pode prejudicar um susto ou uma ação rápida; a curva deve seguir a intenção.

Uma ação pode reunir:

1. Preparação curta, que torna o gesto compreensível.
2. Movimento principal, com direção e velocidade claras.
3. Acomodação, em que as partes terminam o movimento em tempos ligeiramente diferentes.
4. Pausa de leitura, quando a história precisa que se perceba uma informação.

Controlar eventual aleatoriedade por uma configuração fixa do projeto. Não acumular deslocamento a cada quadro nem usar o relógio de reprodução como fonte do movimento. Evitar pequenas oscilações automáticas iguais em todos os personagens.

## Biblioteca de ações

Criar somente movimentos que serão usados, aceitando valores como início, duração, intensidade, direção e pose de destino. Preservar também pausas e variações, para que a reutilização não torne a atuação repetitiva.

| Ação | Controle necessário | Falha a procurar |
| --- | --- | --- |
| Olhar e virar | Pupilas, cabeça e corpo em sequência | Olhos fora da área do rosto ou giro sem vista adequada |
| Apontar | Ombro, cotovelo, pulso e mão específica | Dedo sem direção clara ou braço fora do encaixe |
| Andar | Apoio, balanço das pernas e avanço do corpo | Pé deslizando no chão durante o apoio |
| Segurar objeto | Encaixe da mão, orientação e ordem de desenho | Objeto flutuando ou atravessando a palma |
| Reagir | Mudança de pose, rosto e pausa | Mesmo balanço genérico usado para qualquer emoção |

Ao andar, relacionar a distância percorrida com a duração dos passos. Durante o apoio, manter o pé no mesmo ponto do chão em relação ao cenário. Simplificar a caminhada com um enquadramento mais fechado quando isso servir à história, sem fingir que uma translação do corpo resolveu o movimento dos pés.

Para contato entre duas mãos ou entre mão e objeto, definir onde o contato acontece. Manter esse ponto em comum durante a ação. Inspecionar o intervalo de aproximação e o trecho em que as partes permanecem juntas; o começo e o fim não bastam.

## Cenário e enquadramento

Separar coordenadas do mundo e coordenadas da imagem final. Aplicar o movimento de enquadramento uma vez às partes do cenário; legendas e outros elementos fixos da tela não acompanham esse movimento.

Mover camadas de fundo e primeiro plano em velocidades distintas pode sugerir profundidade. Definir os fatores conforme a composição, sem dar velocidade arbitrária a tudo. Uma aproximação precisa preservar a qualidade de linhas, imagens e texto.

Limitar efeitos de textura, sombra e partículas ao que melhora o estilo. Um personagem bem desenhado, um gesto claro e uma composição limpa devem continuar funcionando sem uma grande quantidade de efeitos.

## Produção de quadros e economia

- Produzir por cena, com configuração registrada e possibilidade de retomada. Não recompor todo o episódio para alterar um gesto isolado.
- Reaproveitar desenhos e fundos que não mudam. Salvar resultados intermediários apenas quando isso reduzir tempo sem perder o acabamento.
- Para decidir o que precisa ser produzido novamente, considerar mudanças no código, desenhos, fontes, tempos, configurações e áudio. Um arquivo intermediário antigo só pode ser reutilizado quando suas entradas continuarem válidas.
- Começar com uma prévia de menor definição para composição e ritmo. Conferir também a cena na definição final antes de multiplicar a produção: a prévia não prova qualidade dos traços, do texto ou das bordas.
- Limitar o trabalho simultâneo à memória e à capacidade do ambiente, mantendo a ordem e os nomes dos quadros. Não supor que executar mais processos sempre acelera.
- Preservar quadros sem perda ou arquivos intermediários de boa qualidade quando disponíveis. Evitar compressões repetidas. Conferir dimensões, frequência e características de som antes de juntar cenas.

Não fixar tempos ou custos de produção sem medir uma cena representativa no ambiente real. Registrar tempo observado e tamanho dos arquivos para estimar o restante, com margem e indicação das cenas mais complexas.

## Voz, legendas e verificação

Montar a linha do tempo a partir do áudio medido. Se houver ajuste autorizado de velocidade, transformar todos os tempos pela mesma regra e conferir a última palavra. Sons e música não devem cobrir a voz.

Desenhar legendas depois das transformações do cenário. Recalcular largura do fundo para o texto real, testar acentos e quebras de linha e conferir a fonte efetivamente usada. Reservar espaço para a ação e para a interface da plataforma; coordenadas de outro vídeo são uma aproximação a conferir.

Verificar os dados do arquivo final com uma ferramenta disponível e abrir o vídeo. Inspecionar passagens entre cenas, ações de contato, começo/fim e amostras ao longo de toda a duração. Um arquivo com duração correta pode conter quadros repetidos, falas cortadas ou ações ruins; conferência de dados e avaliação visual cumprem papéis diferentes.

Entregar junto ao vídeo as fontes editáveis, a configuração, as instruções reais de execução e a relação de recursos externos necessários. Não afirmar que o pacote é reproduzível se ele depender de arquivos temporários não incluídos ou de programas não identificados.
