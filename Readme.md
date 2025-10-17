# GrafanaCreate 🚀

Uma ferramenta de linha de comando para automatizar a criação de dashboards no Grafana a partir de um template, ideal para provisionar rapidamente o monitoramento de novos hosts.

---

### Read in other languages:

* [English (Inglês)](#grafanacreate-english-version)
* [Português (Brasil)](#grafanacreate-versão-em-português)

<br>

---

## GrafanaCreate (Versão em Português)

### ✨ Funcionalidades

* **Criação Rápida**: Gere novos dashboards no Grafana com um único comando.
* **Baseado em Template**: Mantenha um padrão de monitoramento consistente para todos os seus hosts.
* **Customização via Parâmetros**: Personalize o novo dashboard com informações específicas do host, como nome e grupo.

### 🔧 Pré-requisitos

Antes de começar, garanta que você tenha o seguinte pré-requisito:

  **Python 3**: O script foi desenvolvido em Python.
     [Faça o download aqui](https://www.python.org/downloads/)


### ⚙️ Instalação e Configuração

1.  **Clone o repositório:**
    ```bash
    git clone https://github.com/MarceloAntonio/GrafanaCreate
    cd GrafanaCreate
    ```


4.  **Prepare o template:**
    * No Grafana, vá para o dashboard que deseja usar como base.
    * Vá em `Configurações do Dashboard > JSON Model`.
    * Copie todo o conteúdo JSON.
    * Cole o conteúdo no arquivo `template.json` no **diretório raiz do projeto**.

### ▶️ Como Rodar

Com tudo configurado, execute o script a partir da pasta raiz do projeto. Usamos a flag `-m` para executá-lo como um módulo Python.

```bash
python -m grafanacreate.main --hostgroup "Grupo de Servidores" --hostname "NomeDoHost"
````

**Exemplo prático:**

```bash
python -m grafanacreate.main --hostgroup "Servidores Web" --hostname "web-server-01"
```

Após a execução, um novo json será criado para importar para seu Grafana.

### 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

<br>
<br>

-----

## GrafanaCreate (English Version)

### ✨ Features

  * **Quick Creation**: Generate new Grafana dashboards with a single command.
  * **Template-Based**: Maintain a consistent monitoring standard across all your hosts.
  * **Parameter Customization**: Customize the new dashboard with host-specific information.

### 🔧 Prerequisites

Before you start, ensure you have the following:

  **Python 3**: The script is developed in Python.
       [Download it here](https://www.python.org/downloads/)
### ⚙️ Installation and Configuration

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/MarceloAntonio/GrafanaCreate
    cd GrafanaCreate
    ```
        

2.  **Prepare the template:**

      * In Grafana, navigate to the dashboard you want to use as a template.
      * Go to `Dashboard settings > JSON Model`.
      * Copy the entire JSON content.
      * Paste the content into the `template.json` file in the **project's root directory** .
      


### ▶️ How to Run

With everything configured, run the script from the project's root folder. We use the `-m` flag to run it as a Python module.

```bash
python -m grafanacreate.main --hostgroup "Server Group" --hostname "YourHostName"
```

**Practical Example:**

```bash
python -m grafanacreate.main --hostgroup "Web Servers" --hostname "web-server-01"
```

After execution, a new json will be created to import into your Grafana.


### 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

