# Revisão de ícones · 2026-12-04

Base de produção: `406ace0`, com o PR #2 integrado. Nova branch: `fix/icones-referencia-20261204`.

Seis ícones de conteúdo recuperam a geometria Lucide observada na referência editorial: paleta, coração, microscópio, Terra, aperto de mãos e livro aberto. SVGs locais, traço arredondado de 2 unidades e dimensão de 40px. Sem novas dependências no navegador. Licença distribuída com os assets.

Build e verificações estruturais/SEO aprovados para raiz e staging. 117 verificações de navegador locais aprovadas. Comparação dos seis desenhos e dimensões com a referência aprovada em 1440px/390px; capturas em docs/review. CI e publicação da prévia registradas no novo PR. Produção permanece inalterada até aprovação e merge. Nenhuma URL editorial nova, alterada ou removida; seis idiomas preservados. Playwright de desenvolvimento atualizado de 1.65.0 para 1.65.2; auditoria npm sem avisos.

## Histórico do candidato SEO (já integrado)

# Estado

Candidato SEO e interface em revisão no PR #2, branch `feat/seo-metadata`. Produção permanece na main `ba1d46e`; não integrada por este candidato.

## Conteúdo

Oito rotas em português, inglês, espanhol, francês, alemão e italiano, mais página 404. Publicações contém seis títulos; a galeria contém os 87 vídeos identificados na fonte, não um inventário completo do canal. 115 imagens locais.

Textos e traduções extraídos da referência pública. O formulário simulado foi substituído por contato nos canais oficiais. A rota legada `/livro/` usa a ficha de A Renascença Oculta do catálogo, sem os depoimentos e especificações conflitantes do protótipo. Vídeos e embed oficial do Instagram só conectam a terceiros após interação.

## Ambientes e verificação

Builds de raiz e staging, verificação estrutural e 107 verificações locais de navegador aprovados para a atualização. Cobertura inclui desktop, mobile, idiomas, catálogo, links de compra, foco nos painéis e conteúdo sem JavaScript. O PR registra SHA, CI e publicação do candidato vigente. Execuções e evidências atuais ficam no PR e no GitHub Actions. Staging separado, sem CNAME e com noindex. Produção e domínio original não migrados.

Próxima etapa: revisão humana do staging, conteúdo e integrações externas; aprovar o PR antes de produção. A checagem semanal de vídeos prepara PR e staging, nunca merge automático.

## Candidato SEO

Descrições em `content/seo.json`, geração em `tools/seo.py`, revisão editorial em [REVISAO-SEO](docs/REVISAO-SEO.md). Produção atual usa https://civitassolis.org.br/ e base raiz; staging permanece separado. Validar os dois destinos com `python3 tools/check_seo.py` após o build. Novos textos e imagem aguardam revisão humana; a descrição anterior do domínio não migrado é histórica.

Complemento de interface no mesmo candidato: ícones SVG locais nas redes sociais, com aria-label/title e destinos preservados. Bandeiras no seletor dos seis idiomas, mantendo a rota atual ao trocar de idioma. Sem novas dependências ou páginas.

Navegação interna: YouTube e Instagram por extenso no cabeçalho e rodapé. Redes externas mantêm ícones lado a lado; os testes verificam essa distinção e os alvos de toque.
