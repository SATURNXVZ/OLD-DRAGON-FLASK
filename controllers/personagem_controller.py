from flask import render_template, request, session, redirect, url_for
from model import obter_racas, obter_classes, Personagem, dado
import random

class PersonagemController:
    @staticmethod
    def index():
        """Página inicial"""
        return render_template('index.html')
    
    @staticmethod
    def form_criacao():
        """Formulário de criação de personagem"""
        racas = obter_racas()
        classes = obter_classes()
        modo = request.args.get('modo', 'classico')
        return render_template('criacao.html', racas=racas, classes=classes, modo=modo)
    
    @staticmethod
    def criar_personagem():
        """Processar criação de personagem"""
        # Obter dados do formulário
        nome = request.form.get('nome')
        modo = request.form.get('modo')
        raca_id = int(request.form.get('raca'))
        classe_id = int(request.form.get('classe'))
        
        # Salvar na sessão para usar depois
        session['dados_personagem'] = {
            'nome': nome,
            'modo': modo,
            'raca_id': raca_id,
            'classe_id': classe_id
        }
        
        # Gerar valores baseado no modo
        if modo == 'classico':
            # Modo clássico: cria diretamente
            return PersonagemController._criar_personagem_classico()
        elif modo == 'aventureiro':
            # Modo aventureiro: gera 6 valores e vai para tela de escolha
            valores = [dado() for _ in range(6)]
            session['valores_atributos'] = valores
            return redirect(url_for('escolher_atributos', modo='aventureiro'))
        elif modo == 'heroico':
            # Modo heróico: gera 7 valores e vai para tela de escolha
            valores = [dado() for _ in range(7)]
            session['valores_atributos'] = valores
            return redirect(url_for('escolher_atributos', modo='heroico'))
        else:
            return "Modo inválido", 400
    
    @staticmethod
    def escolher_atributos():
        """Tela para escolher onde colocar os atributos"""
        modo = request.args.get('modo')
        valores = session.get('valores_atributos', [])
        
        if not valores:
            return redirect(url_for('form_criacao'))
        
        return render_template('escolher_atributos.html', 
                             valores=valores, 
                             modo=modo,
                             atributos=['forca', 'destreza', 'constituicao', 'inteligencia', 'sabedoria', 'carisma'])
    
    @staticmethod
    def processar_escolha_atributos():
        """Processar a escolha dos atributos"""
        modo = request.form.get('modo')
        valores = session.get('valores_atributos', [])
        dados = session.get('dados_personagem', {})
        
        if not valores or not dados:
            return redirect(url_for('form_criacao'))
        
        # Obter as escolhas do usuário
        atributos_escolhidos = {}
        valores_utilizados = []
        campos_vazios = []
        
        for atributo in ['forca', 'destreza', 'constituicao', 'inteligencia', 'sabedoria', 'carisma']:
            valor = request.form.get(atributo)
            
            if not valor:
                campos_vazios.append(atributo)
            else:
                valor_int = int(valor)
                atributos_escolhidos[atributo] = valor_int
                valores_utilizados.append(valor_int)
        
        # Verificar se todos os atributos foram preenchidos
        if campos_vazios:
            return f"Preencha todos os atributos. Campos vazios: {', '.join(campos_vazios)}", 400
        
        # Verificar se todos os valores utilizados estão na lista original
        for valor in valores_utilizados:
            if valor not in valores:
                return f"Valor inválido selecionado: {valor}. Valores permitidos: {valores}", 400
        
        # Para modo heróico: verificar se usou no máximo 6 valores dos 7
        if modo == 'heroico' and len(valores) == 7:
            if len(valores_utilizados) != 6:
                return "Modo Heróico: Você deve usar exatamente 6 valores dos 7 sorteados.", 400
        
        # Criar personagem final
        racas = obter_racas()
        classes = obter_classes()
        
        raca = next((r for r in racas if r['id'] == dados['raca_id']), None)
        classe_obj = next((c for c in classes if c['id'] == dados['classe_id']), None)
        
        if not raca or not classe_obj:
            return "Raça ou classe inválida", 400
        
        personagem = Personagem(
            nome=dados['nome'],
            classe=classe_obj['nome'],
            race=raca['nome'],
            forca=atributos_escolhidos['forca'],
            des=atributos_escolhidos['destreza'],
            con=atributos_escolhidos['constituicao'],
            int=atributos_escolhidos['inteligencia'],
            sab=atributos_escolhidos['sabedoria'],
            car=atributos_escolhidos['carisma']
        )
        
        # Adicionar informações adicionais
        personagem.mov = raca['mov']
        personagem.infra = raca['infra']
        personagem.alin = raca['alin']
        personagem.habilidade = raca['habilidade']
        personagem.habilidades_classe = classe_obj['habilidade']
        
        # Limpar sessão
        session.pop('valores_atributos', None)
        session.pop('dados_personagem', None)
        
        return render_template('resultado.html', personagem=personagem)
    
    @staticmethod
    def _criar_personagem_classico():
        """Cria personagem no modo clássico (sem escolha de atributos)"""
        dados = session.get('dados_personagem', {})
        racas = obter_racas()
        classes = obter_classes()
        
        raca = next((r for r in racas if r['id'] == dados['raca_id']), None)
        classe_obj = next((c for c in classes if c['id'] == dados['classe_id']), None)
        
        if not raca or not classe_obj:
            return "Raça ou classe inválida", 400
        
        # Gerar atributos no modo clássico
        atributos = {
            'forca': dado(),
            'destreza': dado(),
            'constituicao': dado(),
            'inteligencia': dado(),
            'sabedoria': dado(),
            'carisma': dado()
        }
        
        personagem = Personagem(
            nome=dados['nome'],
            classe=classe_obj['nome'],
            race=raca['nome'],
            forca=atributos['forca'],
            des=atributos['destreza'],
            con=atributos['constituicao'],
            int=atributos['inteligencia'],
            sab=atributos['sabedoria'],
            car=atributos['carisma']
        )
        
        # Adicionar informações adicionais
        personagem.mov = raca['mov']
        personagem.infra = raca['infra']
        personagem.alin = raca['alin']
        personagem.habilidade = raca['habilidade']
        personagem.habilidades_classe = classe_obj['habilidade']
        
        session.pop('dados_personagem', None)
        
        return render_template('resultado.html', personagem=personagem)