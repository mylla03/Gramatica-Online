from database import db
from datetime import datetime
import os

class Assunto(db.Model):
    __tablename__ = "assunto"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    conteudo = db.Column(db.Text, nullable=True)
    imagem = db.Column(db.String(255), nullable=True)
    arquivo_pdf = db.Column(db.String(255), nullable=True)
    atividades = db.relationship("Atividade", back_populates="assunto", lazy=True)
    # Novo atributo — conforme solicitado
    tipo = db.Column(db.String(50), nullable=False, default="USUARIO")
    # Valores permitidos: 'SISTEMA', 'PESQUISA', 'USUARIO'

    def get_imagem_url(self):
        if self.imagem:
            return f"{os.getenv('BASE_URL')}/static/{self.imagem}"
        return None

class Atividade(db.Model):
    __tablename__ = "atividade"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(150), nullable=True)
    dificuldade = db.Column(db.String(50), nullable=True)
    assunto_id = db.Column(db.Integer, db.ForeignKey("assunto.id"), nullable=False)  
    
    assunto = db.relationship("Assunto", back_populates="atividades")
    questoes = db.relationship("Questao", back_populates="atividade", lazy=True, cascade="all, delete-orphan")

class Questao(db.Model):
    __tablename__ = "questao"
    id = db.Column(db.Integer, primary_key=True)
    enunciado = db.Column(db.Text, nullable=False)
    alternativa_a = db.Column(db.Text, nullable=True)
    alternativa_b = db.Column(db.Text, nullable=True)
    alternativa_c = db.Column(db.Text, nullable=True)
    alternativa_d = db.Column(db.Text, nullable=True)
    alternativa_e = db.Column(db.Text, nullable=True)
    resposta_correta = db.Column(db.String(1), nullable=True)
    atividade_id = db.Column(db.Integer, db.ForeignKey("atividade.id"), nullable=False)  
    atividade = db.relationship("Atividade", back_populates="questoes")

class ResultadoAtividade(db.Model):
    __tablename__ = "resultado_atividade"
    
    id = db.Column(db.Integer, primary_key=True)
    usuario_nome = db.Column(db.String(150), nullable=False)
    usuario_matricula = db.Column(db.String(50), nullable=False)
    atividade_numero = db.Column(db.Integer, nullable=True)  
    atividade_chave = db.Column(db.String(100), nullable=True)  
    nota = db.Column(db.Float, nullable=False)
    acertos = db.Column(db.Integer, nullable=False)
    total_questoes = db.Column(db.Integer, nullable=False)
    data_primeira_tentativa = db.Column(db.DateTime, default=datetime.utcnow)
    
    __table_args__ = (
        db.UniqueConstraint('usuario_matricula', 'atividade_numero', name='_usuario_atividade_unico'),
        db.UniqueConstraint('usuario_matricula', 'atividade_chave', name='_usuario_chave_unico'),  
    )
