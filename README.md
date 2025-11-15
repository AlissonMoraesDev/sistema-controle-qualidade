# 🏭 Sistema de Controle de Qualidade de Peças

Sistema interativo em Python para controle de qualidade de peças industriais com validação automática, armazenamento em caixas e geração de relatórios.

<p align="center">
  <img alt="Zingen" src=".github/preview.png" width="100%">
</p>

## 📋 Índice

- [Problema Resolvido](#-problema-resolvido)
- [Funcionalidades](#-funcionalidades)
- [Requisitos](#-requisitos)
- [Instalação](#-instalação)
- [Como Usar](#-como-usar)
- [Critérios de Qualidade](#-critérios-de-qualidade)
- [Estrutura do Código](#-estrutura-do-código)
- [Melhorias Futuras](#-melhorias-futuras)
- [Contribuindo](#-contribuindo)
- [Licença](#-licença)

## 🎯 Problema Resolvido

### Dor Principal

Empresas de manufatura enfrentam desafios no controle de qualidade manual:

- ❌ Verificação manual propensa a erros humanos
- ❌ Falta de rastreabilidade de peças reprovadas
- ❌ Dificuldade em organizar peças aprovadas em lotes
- ❌ Ausência de relatórios consolidados para análise
- ❌ Tempo excessivo gasto em processos manuais

### Solução Oferecida

✅ **Automação completa** do processo de controle de qualidade
✅ **Validação instantânea** baseada em critérios técnicos
✅ **Organização automática** em caixas de armazenamento
✅ **Rastreabilidade total** de peças aprovadas e reprovadas
✅ **Relatórios detalhados** para tomada de decisão

## ✨ Funcionalidades

### 1. Cadastro de Peças

- Registro individual com ID único
- Validação em tempo real
- Feedback visual colorido (aprovado/reprovado)

### 2. Listagem Inteligente

- Visualização separada de peças aprovadas e reprovadas
- Exibição dos motivos de reprovação
- Contadores automáticos

### 3. Gerenciamento de Peças

- Remoção de peças cadastradas
- Reprocessamento automático do sistema
- Atualização de estatísticas

### 4. Sistema de Caixas

- Armazenamento automático de peças aprovadas
- Capacidade de 10 peças por caixa
- Fechamento e abertura automática de caixas
- Listagem de caixas fechadas com conteúdo detalhado

### 5. Relatório Consolidado

- Total de peças processadas
- Taxa de aprovação/reprovação
- Detalhes de peças reprovadas
- Status de todas as caixas

## 🔧 Requisitos

- Python 3.7 ou superior
- Sistema operacional: Windows, Linux ou macOS
- Terminal com suporte a cores ANSI

## 📥 Instalação

```bash
# Clone o repositório
git clone https://github.com/alissonmoraesdev/sistema-controle-qualidade.git

# Entre no diretório
cd sistema-controle-qualidade

# Execute o sistema
python3 sistema_qualidade.py
```

## 🚀 Como Usar

### Iniciando o Sistema

```bash
python3 sistema_qualidade.py
```

### Menu Principal

```
🏭  SISTEMA DE CONTROLE DE QUALIDADE DE PEÇAS
============================================================

1. 📝 Cadastrar nova peça
2. 📋 Listar peças aprovadas/reprovadas
3. 🗑️  Remover peça cadastrada
4. 📦 Listar caixas fechadas
5. 📊 Gerar relatório final
6. 🚪 Sair do Sistema
```

### Exemplo de Uso

#### 1️⃣ Cadastrando uma Peça

```
Escolha uma opção: 1

Digite os dados da peça:
  ID da peça: P001
  Peso (em gramas): 100
  Cor (azul/verde): azul
  Comprimento (em cm): 15

✓ Peça P001 APROVADA
✓ Peça P001 cadastrada com sucesso!
```

#### 2️⃣ Peça Reprovada

```
  ID da peça: P002
  Peso (em gramas): 110
  Cor (azul/verde): vermelho
  Comprimento (em cm): 25

✗ Peça P002 REPROVADA
  - Peso fora do padrão: 110g (esperado: 95.0-105.0g)
  - Cor inválida: vermelho (esperado: azul ou verde)
  - Comprimento fora do padrão: 25cm (esperado: 10.0-20.0cm)
```

#### 3️⃣ Caixa Fechada Automaticamente

```
📦 Caixa 1 FECHADA (10 peças)
📦 Nova Caixa 2 ABERTA
```

## 📏 Critérios de Qualidade

| Atributo        | Valor Mínimo | Valor Máximo | Valores Válidos |
| --------------- | ------------ | ------------ | --------------- |
| **Peso**        | 95.0g        | 105.0g       | -               |
| **Cor**         | -            | -            | azul, verde     |
| **Comprimento** | 10.0cm       | 20.0cm       | -               |

**Regra de Aprovação:** A peça deve atender a **TODOS** os critérios simultaneamente.

## 🗂️ Estrutura do Código

### Variáveis Globais

```python
todas_pecas = []          # Lista de todas as peças cadastradas
caixas = [[]]             # Sistema de caixas (lista de listas)
pecas_reprovadas = []     # Tuplas (peça, motivos)
total_aprovadas = 0       # Contador de aprovadas
total_reprovadas = 0      # Contador de reprovadas
```

### Funções Principais

| Função                          | Descrição                                 |
| ------------------------------- | ----------------------------------------- |
| `avaliar_peca(peca)`            | Valida peça contra critérios de qualidade |
| `processar_peca(peca)`          | Processa e armazena/reprova peça          |
| `armazenar_peca_aprovada(peca)` | Adiciona peça em caixa disponível         |
| `cadastrar_peca()`              | Interface de cadastro                     |
| `listar_pecas()`                | Exibe peças aprovadas e reprovadas        |
| `remover_peca()`                | Remove e reprocessa sistema               |
| `listar_caixas_fechadas()`      | Mostra caixas completas                   |
| `gerar_relatorio()`             | Relatório consolidado                     |

### Fluxo de Dados

```
[Cadastro] → [Avaliação] → {Aprovada?}
                              ↓ Sim        ↓ Não
                         [Armazenar]  [Rejeitar]
                              ↓
                      [Sistema de Caixas]
```

## 🚀 Melhorias Futuras

### Curto Prazo (Básicas)

- [ ] **Persistência de dados**: Salvar/carregar dados em arquivo JSON ou CSV
- [ ] **Validação de entrada**: Melhor tratamento de erros e exceções
- [ ] **Busca de peças**: Buscar por ID, cor ou status
- [ ] **Exportação de relatórios**: Gerar PDF ou Excel
- [ ] **Configuração personalizável**: Alterar critérios de qualidade via arquivo config

### Médio Prazo (Intermediárias)

- [ ] **Interface gráfica (GUI)**: Implementar com Tkinter ou PyQt
- [ ] **Banco de dados**: Migrar para SQLite ou PostgreSQL
- [ ] **Autenticação**: Sistema de login para múltiplos usuários
- [ ] **Logs de auditoria**: Registrar todas as operações realizadas
- [ ] **Estatísticas avançadas**: Gráficos de tendências e análises
- [ ] **Impressão de etiquetas**: Gerar códigos de barras/QR codes
- [ ] **Notificações**: Alertas quando caixas são fechadas

### Longo Prazo (Avançadas)

- [ ] **API REST**: Expor funcionalidades via API
- [ ] **Dashboard web**: Interface web com Django/Flask
- [ ] **Integração IoT**: Conectar com sensores de peso e medição
- [ ] **Machine Learning**: Predição de defeitos baseada em histórico
- [ ] **Sistema multi-linha**: Gerenciar múltiplas linhas de produção
- [ ] **Rastreamento por lote**: Vincular peças a fornecedores
- [ ] **Integração ERP**: Conectar com sistemas empresariais
- [ ] **Aplicativo mobile**: Versão Android/iOS
- [ ] **Blockchain**: Rastreabilidade imutável de qualidade

### Otimizações Técnicas

- [ ] **Testes unitários**: Implementar pytest para todas as funções
- [ ] **Documentação**: Adicionar docstrings detalhadas
- [ ] **Type hints**: Melhorar tipagem estática
- [ ] **Refatoração**: Separar em módulos (models, views, controllers)
- [ ] **Performance**: Otimizar para grandes volumes de dados
- [ ] **Containerização**: Criar Dockerfile

## 🤝 Contribuindo

Contribuições são bem-vindas! Para contribuir:

1. Faça um Fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona MinhaFeature'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abra um Pull Request

### Diretrizes

- Mantenha o código limpo e comentado
- Siga as convenções PEP 8
- Adicione testes para novas funcionalidades
- Atualize a documentação quando necessário

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 👨‍💻 Autor

**Alisson Moraes**

Desenvolvido com ❤️ para otimizar processos de controle de qualidade

---

## 📞 Suporte

- 🐛 **Issues**: Para reportar bugs ou sugerir melhorias
- 💬 **Discussions**: Para perguntas e discussões gerais
- 📧 **Email**: alissonmoraesdev@gmail.com

## 🌟 Agradecimentos

Agradecimentos especiais a todos que contribuírem para este projeto!

---

**⭐ Se este projeto foi útil para você, considere dar uma estrela no GitHub!**
