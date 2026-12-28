# Downloader para Calaméo

Um script simples em Python com interface gráfica (GUI) para baixar livros e publicações da plataforma Calaméo (E qualquer portal com a mesma engine). A ferramenta baixa as páginas no formato vetorial de alta qualidade (`.svgz`), converte-as para PDF e as une em um único arquivo final.

![Screenshot da Aplicação](https://github.com/rbmeneses/Downloader-Calameo-via-link-de-p-gina-/blob/main/camaleo5.PNG) 


## ✨ Funcionalidades

-   **Interface Gráfica Simples:** Fácil de usar, construída com Tkinter.
-   **Alta Qualidade:** Baixa as páginas no formato vetorial SVGZ, garantindo a máxima qualidade de texto e imagem.
-   **Conversão para PDF:** Converte e une todas as páginas em um único arquivo PDF.
-   **Nome de Arquivo Personalizado:** Permite ao usuário definir o título do livro para nomear o arquivo final.
-   **Log de Atividades:** Exibe o progresso e possíveis erros em tempo real dentro da aplicação.

## 🚀 Como Usar

### Pré-requisitos

-   [Python 3](https://www.python.org/downloads/) instalado.
-   O navegador Google Chrome ou Firefox.

### 1. Instalação das Dependências

Abra seu terminal ou CMD e instale as bibliotecas necessárias com o pip:

```bash
pip install requests PyPDF2 cairosvg progressbar2
```

**Observação:** A biblioteca `cairosvg` pode ter dependências externas em alguns sistemas operacionais (como o GTK+ no Windows). Se encontrar erros, consulte a [documentação de instalação do Cairosvg](https://cairosvg.org/documentation/).

### 2. Obtendo a URL da Página

Este script requer a URL de uma das páginas do livro, pois ela contém um token de acesso temporário.

> **⚠️ DICA IMPORTANTE SOBRE O TOKEN DE ACESSO**
>
> O link da página (`p1.svgz...`) contém uma chave de acesso (`_token_`) que **expira em cerca de 60 segundos** após a publicação ser carregada no navegador.
>
> No entanto, assim que você vira a primeira página no visualizador e o link `.svgz` aparece na aba "Rede", **esse token se torna válido por mais tempo** (geralmente até você fechar a aba).
>
> **Em resumo:** Após abrir a publicação, realize os passos abaixo sem muita demora para garantir que o token copiado ainda esteja ativo.

Siga os passos para obter o link:

1.  Abra a publicação do Calaméo no seu navegador.
2.  Pressione `F12` para abrir as **Ferramentas de Desenvolvedor**.
3.  Vá para a aba **Rede** (ou **Network**).
4.  No campo de filtro, digite `.svgz`.
5.  Role algumas páginas do livro no visualizador do Calaméo até que um arquivo apareça na lista (ex: `p1.svgz`, `p2.svgz`...).
6.  Clique com o botão direito no nome do arquivo, vá em **Copiar** > **Copiar endereço do link**.
7.  Este é o link que você deve colar no primeiro campo do programa.

![Como encontrar a URL](https://github.com/rbmeneses/Downloader-Calameo-via-link-de-p-gina-/blob/main/camaleo2.PNG)

### 3. Executando o Script

1.  Execute o script Python:
    ```bash
    python Calameo_Download3.py
    ```
2.  **Cole a URL** que você copiou no primeiro campo.
3.  Digite o **número total de páginas** da publicação.
4.  Digite o **título do livro** para nomear o arquivo PDF.
5.  Clique em **"Baixar Livro"** e aguarde o processo terminar. O arquivo PDF será salvo na mesma pasta onde o script está localizado.

## 🛠️ Tecnologias Utilizadas

-   **Python 3**
-   **Tkinter:** Para a interface gráfica.
-   **Requests:** Para fazer os downloads das páginas.
-   **Cairosvg:** Para converter os arquivos SVG para PDF.
-   **PyPDF2:** Para unir as páginas em um único PDF.
-   **Progressbar2:** Para exibir a barra de progresso.

## ⚠️ Aviso Legal

Esta ferramenta foi desenvolvida para fins educacionais e para permitir o backup de publicações às quais você tem direito de acesso. O download de conteúdo protegido por direitos autorais sem a devida permissão pode ser ilegal. Use esta ferramenta de forma responsável e respeite os direitos dos criadores de conteúdo.
