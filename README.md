📘 Facebook Public Page Scraper – Python (macOS Compatible)

Extrai publicações de páginas públicas do Facebook, filtra por palavras-chave e gera um PDF organizado com texto + imagens.

📝 Descrição do Projeto

Este projeto consiste em um script Python capaz de:

Acessar uma página pública do Facebook

Rolar automaticamente a linha do tempo até alcançar o ano de 2020

Localizar postagens que contenham palavras-chave específicas

Extrair:

Texto da postagem

Data

Imagens associadas

Organizar e salvar tudo em:

Arquivos estruturados

Pasta com as imagens

PDF final contendo os posts filtrados

O script funciona no macOS e foi pensado para atender projetos de scraping leve (respeitando o acesso a conteúdo público).

🚀 Funcionalidades
Função	Descrição
🔎 Scraping automatizado	Rola a timeline da página até 2020 via Selenium
🧠 Filtro por palavras-chave	Identifica posts relevantes com base em uma lista fornecida
🖼️ Download de mídia	Baixa automaticamente as imagens de cada postagem
📄 Geração de PDF	Compila os posts filtrados (texto + imagens) em um PDF bem formatado
🧱 Arquitetura modular	Código dividido em módulos simples e fáceis de entender
🧩 Tecnologias Utilizadas

Python 3

Selenium – automação do navegador

BeautifulSoup4 – análise de HTML

Requests – download de imagens

FPDF2 – criação do PDF

ChromeDriver – automação no macOS

📂 Estrutura do Projeto
facebook_scraper/
├─ src/
│  ├─ config.py          # Configurações gerais
│  ├─ scraper.py         # Scraping da timeline
│  ├─ extractor.py       # Filtro e limpeza de dados
│  ├─ download_media.py  # Salvamento das imagens
│  ├─ build_pdf.py       # Geração do PDF final
│  └─ main.py            # Pipeline completo
├─ output/
│  ├─ images/            # Imagens baixadas
│  ├─ data.json          # Posts brutos extraídos
│  └─ posts_filtrados.pdf
├─ requirements.txt
└─ README.md

⚙️ Instalação
1. Clone o repositório
git clone https://github.com/seuusuario/facebook-scraper
cd facebook-scraper

2. Crie um ambiente virtual (opcional, mas recomendado)
python3 -m venv venv
source venv/bin/activate

3. Instale as dependências
pip install -r requirements.txt

4. Instale o ChromeDriver (macOS)

Faça o download em:

https://googlechromelabs.github.io/chrome-for-testing/

Depois coloque o binário no PATH:

chmod +x chromedriver
sudo mv chromedriver /usr/local/bin/

▶️ Como Usar

Abra o arquivo config.py e configure:

URL da página do Facebook

Lista de palavras-chave

Ano limite

Caminhos de saída

Execute o pipeline completo:

python src/main.py


Ao finalizar, você encontrará:

Dados extraídos → output/data.json

Imagens extraídas → output/images/

PDF final → output/posts_filtrados.pdf

📑 Exemplo de Configuração (config.py)
FACEBOOK_PAGE_URL = "https://www.facebook.com/alguma_pagina_publica"
YEAR_LIMIT = 2020

KEYWORDS = [
    "promoção",
    "evento",
    "anúncio"
]

OUTPUT_DIR = "output"
IMAGES_DIR = f"{OUTPUT_DIR}/images"
DATA_JSON = f"{OUTPUT_DIR}/data.json"
PDF_PATH = f"{OUTPUT_DIR}/posts_filtrados.pdf"

⚠️ Atenção – Importante

Este projeto:

Acessa apenas conteúdo público

Segue limites naturais de rolagem para evitar comportamentos abusivos

É apenas uma ferramenta educacional e de demonstração

O uso comercial deve respeitar os Termos de Serviço do Facebook

📌 Possíveis Melhorias Futuras

Suporte a Playwright (mais estável que Selenium em alguns casos)

Templates visuais para o PDF

Integração com Facebook Graph API (quando autorizado)

Extração de comentários e reações

👨‍💻 Autor

Hallan de Sousa Brito
Desenvolvedor Python & C# | Back-end | Data | Automação