---
title: Visualização de dados
sidebar_position: 2
---

# Introdução 

&emsp; A proposta de visualização dos dados é o que define e justifica como a interface e a experiência do usuário (UX/UI) vão ser aplicadas no sistema. Nesta proposta, é organizado como as informações geradas serão apresentadas para o usuário dentro da plataforma de forma compreensível, simples e intuitiva. Assim, é possível não apenas mostrar os dados, mas também torná-los úteis para uma tomada de desição mais acertiva. 

&emsp; O sistema atende dois perfis principais de usuários: o administrador, que tem o poder de adicionar pessoas e bombas, e os técnicos de manutenção, que de fato visualizam e lidam com os dados coletados.

&emsp; A arquitetura das visualizações foi desenvolvida para fornecer as informações de forma direta e simplificada para uma visão gerencial rápida (Painel Admin/Tela Máquinas) e, simultaneamente, oferecer uma visualização detalhada e acionável para o pessoal técnico (Tela Máquina X). Além disso, permite a requisição de novas previsões em tempo real para uma tomada de decisão ainda mais certeira. 

## Login

&emsp; O A tela de login é simplificada, pedindo apenas e-mail e senha do usuário. Além disso, não possui botão para cadastro, já que isso é feito pelo administrador.


<p style={{textAlign: 'center'}}>Figura 1 -Tela de Login</p>
<div style={{margin: 25}}>
    <div style={{textAlign: 'center'}}>
        <img src={require("../../static/img/login.png").default} style={{width: 800}} alt="Tela de Login" />
        <br />
    </div>
</div>
<p style={{textAlign: 'center'}}>Fonte: Os autores (2025)</p>


## Painel de Admin

&emsp; O painel de administrador é onde o gerente da equipe consegue ter uma visão geral dos usuários, bombas e modelos.

### Usuários 
&emsp; A aba de usuários permite que o administrador adicione novas pessoas à equipe e define o nível de permissão do usuário, decidindo o que será ou não exibido para ele.


<p style={{textAlign: 'center'}}>Figura 2 -Usuários</p>
<div style={{margin: 25}}>
    <div style={{textAlign: 'center'}}>
        <img src={require("../../static/img/usuarios.jpg").default} style={{width: 800}} alt="Usuários" />
        <br />
    </div>
</div>
<p style={{textAlign: 'center'}}>Fonte: Os autores (2025)</p>

### Modelos e Bombas

&emsp; A aba de modelos e bombas permite adicionar, excluir e editar as bombas cadastradas no sistema para serem monitoradas. Além disso, é possível ver os sistemas gerados e a acurácia de cada um deles. 

<p style={{textAlign: 'center'}}>Figura 3 -Modelos e Bombas</p>
<div style={{margin: 25}}>
    <div style={{textAlign: 'center'}}>
        <img src={require("../../static/img/modelos-e-bombas.jpg").default} style={{width: 800}} alt="Modelos e Bombas" />
        <br />
    </div>
</div>
<p style={{textAlign: 'center'}}>Fonte: Os autores (2025)</p>


## Tela de Máquinas

&emsp; Na tela de máquinas são exibidas todas as motobombas cadastradas no sistema, mostrando seu código, contratante e localização. 

<p style={{textAlign: 'center'}}>Figura 4 -Motobombas</p>
<div style={{margin: 25}}>
    <div style={{textAlign: 'center'}}>
        <img src={require("../../static/img/maquinas.png").default} style={{width: 800}} alt="Tela de Maquinas" />
        <br />
    </div>
</div>
<p style={{textAlign: 'center'}}>Fonte: Os autores (2025)</p>


### Tela da máquina

&emsp; Além disso, ao clicar no botão ver detalhes, é possível ver mais informações sobre cada uma das bombas, como o tempo previsto até a próxima falha assim como a precisão do modelo que está fazendo aquela previsão. Além disso, aqui é possível requisitar uma nova previsão e também ver o histórico de manutenções anteriores, mantendo uma transparência e integração entre todos as etapas do processo.


<p style={{textAlign: 'center'}}>Figura 5 -Tela da máquina</p>
<div style={{margin: 25}}>
    <div style={{textAlign: 'center'}}>
        <img src={require("../../static/img/maquina_x.jpg").default} style={{width: 800}} alt="Tela da máquinas" />
        <br />
    </div>
</div>
<p style={{textAlign: 'center'}}>Fonte: Os autores (2025)</p>


# Conclusão 

&emsp; O desenvolvimento do front-end teve como base os requisitos funcionais e não funcionais desenvolvidos no início do projeto, além de manter consistência entre os

&emsp; O design e desenvolvimento prioriza a usabilidade e consistência, apresentando um tema de alto contraste, organização lógica da informação e foco nas métricas e previsões e garantindo que todos os perfis de usuários tenham acesso rápido e claro às informações relevantes para suas funções. Além disso a estrutura de implementação assegura que o projeto possua boas práticas de código, sendo escalável e de fácil manutenção