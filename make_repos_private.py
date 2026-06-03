import subprocess
import sys

REPOS_TO_MAKE_PRIVATE = [
    "CalculadoraPY",
    "MeusPrimeirosCodigos",
    "Python-PD",
    "AulasTypeScriptGlaucia",
    "Curso-Javascript",
    "CursoRockseatJavaScript",
    "DigitalHouse-DisneyPlus",
    "DigitalHouse-Netflix",
    "DIO-interface-da-Netflix",
    "Gama-SheikeLive",
    "Linguagem-Curriculo",
    "lojageek",
    "Trabalho-Caixa-de-Cores",
    "Trabalho-com-css",
    "Tecnologia-Unica-Form",
    "challenge-amigo-secreto_pt",
    "skills-code-with-codespaces",
    "rafaballerini",
    "ComoSubirGit",
    "hello-github-actions",
    "request.py"
]

def check_gh_auth():
    try:
        res = subprocess.run(["gh", "auth", "status"], capture_output=True, text=True)
        if "Logged in to github.com" in res.stdout or "Logged in to github.com" in res.stderr:
            return True
        return False
    except Exception:
        return False

def make_private():
    if not check_gh_auth():
        print("Erro: O GitHub CLI ('gh') nao esta autenticado.")
        print("Por favor, execute o comando abaixo no seu terminal para se autenticar no GitHub:")
        print("    gh auth login")
        print("Depois de se autenticar, execute este script novamente.")
        return

    print("Iniciando curadoria de repositorios...")
    for repo in REPOS_TO_MAKE_PRIVATE:
        repo_fullname = f"TearG/{repo}"
        print(f"Alterando visibilidade de {repo_fullname} para PRIVADO...")
        try:
            # Run gh repo edit <repo> --visibility private -y (non-interactive)
            res = subprocess.run(
                ["gh", "repo", "edit", repo_fullname, "--visibility", "private", "-y"],
                capture_output=True, text=True, check=True
            )
            print(f"-> {repo} alterado para privado com sucesso!")
        except subprocess.CalledProcessError as e:
            print(f"-> Falha ao alterar {repo}: {e.stderr.strip()}")
        except Exception as e:
            print(f"-> Erro inesperado ao alterar {repo}: {e}")

if __name__ == "__main__":
    make_private()
