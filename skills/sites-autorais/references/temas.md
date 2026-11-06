# Temas, identidade e estado

## Separar dimensões diferentes

Tema é uma direção estética; modo claro/escuro adapta luminosidade; intensidade de efeitos adapta movimento e custo. Esses estados não devem se sobrepor por acidente.

```text
presentation = {
  theme: "direcao-autorizada",
  mode: "system | light | dark",
  effects: "system | lite | full"
}
```

Conteúdo, idioma, navegação e estado de formulários pertencem a outras dimensões. Trocar aparência não pode reiniciar a tarefa, perder dados nem mudar idioma sem pedido.

## Projetar além da paleta

Para cada direção, definir uma gramática com vocabulário controlado:

| Dimensão | Decisão possível |
|---|---|
| Letras | família, peso, largura, altura de linha, papéis de títulos e informações |
| Proporções | largura de conteúdo, escala dos títulos, densidade e espaços |
| Composição | imagens dominantes, colunas, agrupamentos e alinhamentos |
| Formas | cantos, recortes, espessura e desenho de bordas |
| Material | papel, tinta, tecido, vidro ou superfície neutra, conforme o projeto |
| Iconografia | espessura, preenchimento e relação com rótulos |
| Movimento | seco, contínuo, elástico, por encaixe ou quase imóvel |
| Estados | foco, seleção, erro, sucesso, indisponibilidade |

Não é necessário variar todas as dimensões. Variar as que reforçam o conceito. Uma prévia deve revelar diferença de composição e letras, não só de cor.

Conservar uma continuidade da marca: linguagem, conteúdo, objeto central ou outro elemento reconhecível. Doze temas não são automaticamente melhores que dois. Temas pouco distintos ou que pioram tarefas podem ser eliminados.

## Valores por função

Usar tokens (valores nomeados por função) para fundo, superfície, texto, texto auxiliar, borda, destaque, texto sobre destaque, foco, sucesso e perigo. Evitar espalhar cores literais por componentes.

Uma cor de marca não serve automaticamente como texto em fundos claros e escuros. Definir pares próprios para cada modo. Contraste, seleção, foco, links, sombras e imagens precisam ser conferidos em ambos. Inverter cores é insuficiente.

Letras, cantos, densidade e curvas de movimento também podem ser valores compartilhados. Usar identificadores de direção no elemento raiz e regras específicas para mudanças estruturais. Evitar uma regra condicional por tema em cada componente.

## Fonte única para prévia e aplicação

Se houver seletor com prévias, ambas devem derivar da mesma definição. A amostra pode simplificar conteúdo, mas precisa representar letras, cores e proporções reais. Não manter uma imagem bonita de um tema que o site não consegue aplicar.

No larperCord, dados gerados a partir de arquivos de tema alimentam cores, arranjos e demonstrações. Em outro projeto, um objeto de configuração, arquivos de estilo organizados ou o sistema já existente podem cumprir o mesmo papel. Não criar uma linguagem própria de temas sem necessidade.

Definições devem ser completas e verificáveis. Garantir identificadores estáveis, modos esperados e valores essenciais. Ao trocar tema, substituir a configuração inteira necessária ou limpar valores antigos; não deixar propriedades do tema anterior vazarem.

## Aplicar antes de aparecer

Resolver a preferência salva antes da primeira pintura, quando a arquitetura permitir. Em página renderizada no servidor, alinhar o estado inicial entre servidor e navegador; em página estática, um trecho mínimo antes dos estilos visíveis pode definir atributos. Respeitar a política de segurança do projeto em vez de introduzir código embutido proibido.

Validar a preferência contra os temas existentes; tratar armazenamento bloqueado, valores antigos e texto inválido. Se falhar, usar o padrão autorizado. Sem preferência explícita, respeitar o modo do sistema quando isso fizer parte do projeto.

Não atribuir configurações arbitrárias do armazenamento diretamente como estilos. O valor salvo escolhe entre definições conhecidas.

## Transição e persistência

Distinguir aplicação do estado e animação de transição. A primeira deve funcionar sozinha. A transição coordena somente a apresentação e pode ser removida sem perda funcional.

Uma arquitetura pequena pode ter: resolver preferência → aplicar atributos e valores → sincronizar controles → informar dependentes → persistir escolha explícita. Um evento de mudança permite que demonstração, ilustração e comparador atualizem suas próprias cores sem conhecer o controle que originou a ação.

Separar prévia temporária de escolha confirmada. Passar o ponteiro numa amostra não deve sobrescrever preferência salva. Na referência, o ciclo da demonstração é diferente do tema selecionado da página; preservar essa distinção se reproduzir o mecanismo.

Para escolhas rápidas, o destino mais recente vence. Evitar que um temporizador antigo salve outro tema depois. A preferência por menos movimento conclui no destino sem executar a cena espacial. Ver [movimento.md](movimento.md).

## Disposição variável sem desorientação

Mudar densidade, enquadramento e agrupamentos pode tornar uma direção realmente distinta. Manter nomes, ações e sequência de leitura previsíveis. Não mover controles reais para locais opostos apenas para provar variedade.

Se o objetivo do produto for justamente reorganização, preservar identidade das partes, posição de foco e contexto. Em demonstrações, partes decorativas podem viajar livremente; em formulários, controles ativos exigem continuidade mais cuidadosa.

## Conferir a matriz de estados

Testar cada tema publicado em claro/escuro, tela estreita e larga, repouso, foco, seleção, erro e movimento reduzido. Não deixar o tema mais chamativo ser o único bem acabado.

Perguntas decisivas: a maior palavra cabe? A foto ainda combina? O texto auxiliar continua legível? O foco aparece sobre o destaque? A troca mantém formulários e rolagem? Uma prévia e o resultado final concordam? Desativar efeitos preserva a diferença estética?
