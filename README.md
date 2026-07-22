# 🛒 Gerenciador de Compras e Orçamento Familiar

Um programa simples, eficiente e interativo desenvolvido em Python para auxiliar no controle de gastos em supermercados ou feiras. O sistema permite cadastrar produtos, definir um limite de orçamento e visualizar um resumo detalhado em formato de tabela no terminal.

> 🎓 **Origem do Projeto:** Desenvolvido como projeto prático durante os meus estudos no **Curso em Vídeo (Prof. Gustavo Guanabara)**, aplicando os conhecimentos adquiridos até a **Aula 18 (Listas Compostas)** do Mundo 3.

---

## ⚙️ Como Funciona?

1. **Definição de Orçamento:** Ao iniciar, o programa solicita ao usuário o valor total disponível para gastar.
2. **Cadastro Contínuo:** O usuário cadastra os produtos informando:
   - Nome do item
   - Quantidade comprada
   - Preço unitário (R$)
3. **Cálculo Automático:** O sistema calcula o subtotal de cada produto e atualiza o total geral em tempo real.
4. **Relatório Final:** Após encerrar as inserções, o programa gera:
   - Uma tabela organizada e alinhada com todos os itens cadastrados.
   - O valor total gasto.
   - Um alerta informando se a compra ficou **dentro do orçamento** (mostrando o troco/sobra) ou se **ultrapassou o limite** (mostrando a diferença).

---

## 🖥️ Demonstração da Saída (Terminal)

```text
=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-
                   GERENCIADOR DE COMPRAS                   
=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-
Qual é seu orçamento? R$ 50.00
----------------------------------------
Nome: Toddy
Quantidade: 1
Preço R$: 17.00
Quer continuar? [S/N]: S
----------------------------------------
Nome: Leite
Quantidade: 2
Preço R$: 4.50
Quer continuar? [S/N]: N
=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-
          RESULTADO DA COMPRA           
=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-
NOME            QTD    PREÇO UN. 
-----------------------------------
Toddy           1      R$ 17.00  
Leite           2      R$ 4.50   
=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-
            TOTAL DA COMPRA             
                R$ 26.00                
=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-
✅ Dentro do orçamento! Sobraram R$ 24.00.
