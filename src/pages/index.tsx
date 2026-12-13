import Head from 'next/head';
import Image from 'next/image';
import { ArrowDown, ArrowUpRight, AudioLines, Video, CalendarCheck, Sprout, ShieldCheck, ScanFace } from 'lucide-react';

const products = [
  { name: 'Neft', domain: 'neft.com.br', Icon: AudioLines, text: 'Atendimento para empresas e concessionárias. A equipe acompanha as conversas e assume quando o cliente precisa falar com uma pessoa.' },
  { name: 'Videochamada', domain: 'videochamada.com.br', Icon: Video, text: 'API para integrar chamadas de vídeo a sites e aplicativos. O usuário entra na sala sem sair do produto que já usa.' },
  { name: 'OláSUS', domain: 'olasus.com.br', Icon: CalendarCheck, text: 'Confirmação de consultas pelo WhatsApp para unidades de saúde que usam o prontuário eletrônico PEC e-SUS.' },
  { name: 'Qual Minha Origem', domain: 'qualminhaorigem.com.br', Icon: Sprout, text: 'Rastreabilidade de alimentos da lavoura à mesa. Quem compra pode conhecer a origem do que consome.' },
  { name: 'Hextrue', domain: 'hextrue.com', Icon: ShieldCheck, text: 'Segurança digital para empresas. A Hextrue realiza testes de segurança, monitora ameaças e ajuda equipes a responder a incidentes.' },
  { name: 'Certevera', domain: 'certevera.com', Icon: ScanFace, text: 'Verificação de identidade por vídeo. Uma IA conduz a entrevista, compara o rosto com o documento e analisa as respostas.' },
];
const url = 'https://bernardogontijo.com/';
const title = 'Bernardo Gontijo | Fundador da Neft e engenheiro de software';
const description = 'Conheça a trajetória de Bernardo Gontijo em Belo Horizonte e os produtos que desenvolve com sua equipe: Neft, Videochamada, OláSUS, Qual Minha Origem, Hextrue e Certevera.';
const image = url + 'images/IMG_4274.jpeg';
const linkedin = 'https://www.linkedin.com/in/bernardo-gontijo/';
const github = 'https://github.com/bernardogontijo';
const profile = {
  '@context': 'https://schema.org', '@type': 'ProfilePage', url,
  mainEntity: {
    '@type': 'Person', name: 'Bernardo Gontijo', image, url,
    jobTitle: 'Fundador e CEO', sameAs: [linkedin, github],
    worksFor: { '@type': 'Organization', name: 'Neft', url: 'https://neft.com.br/' },
  },
};

export default function Home() {
  return <div className="folio" id="inicio">
    <Head>
      <title>{title}</title>
      <meta name="description" content={description} />
      <link rel="canonical" href={url} />
      <meta property="og:type" content="profile" />
      <meta property="og:locale" content="pt_BR" />
      <meta property="og:url" content={url} />
      <meta property="og:title" content={title} />
      <meta property="og:description" content={description} />
      <meta property="og:image" content={image} />
      <meta name="twitter:card" content="summary" />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(profile) }} />
    </Head>
    <header>
      <a className="mark" href="#inicio" aria-label="Bernardo Gontijo, início">BG<span>.</span></a>
      <nav><a href="#produtos">Produtos</a><a href="#sobre">Sobre</a><a href="#contato">Contato <ArrowDown size={16}/></a></nav>
    </header>
    <main>
      <section className="intro">
        <div>
          <small>Empreendedor e engenheiro de software</small>
          <h1>Bernardo<br/><em>Gontijo</em><span>.</span></h1>
          <p>Fundei a Neft em 2019. Hoje, em Belo Horizonte, lidero uma equipe que cria software para atendimento, vídeo, saúde e agricultura.</p>
          <a className="cta" href="#produtos">Conheça os produtos <ArrowDown size={19}/></a>
        </div>
        <figure>
          <Image priority src="/images/IMG_4274.jpeg" width={600} height={840} alt="Retrato de Bernardo Gontijo"/>
          <svg viewBox="-100 -100 200 200" aria-hidden="true">
            {Array.from({length: 24}, (_, i) => <ellipse key={i} rx="35" ry="96" transform={`rotate(${i * 7.5})`}/>)}
          </svg>
        </figure>
      </section>
      <section id="produtos">
        <small>Portfólio</small>
        <h2>Produtos e empresas</h2>
        {products.map(({name, domain, Icon, text}) =>
          <a className="product" href={'https://' + domain + '/'} key={domain}>
            <Icon/><div><h3>{name}</h3><span>{domain}</span></div><p>{text}</p><ArrowUpRight/>
          </a>)}
      </section>
      <section id="sobre">
        <small>Sobre mim</small>
        <h2 id="experiencia">Da mecânica ao software</h2>
        <p>Estudei Engenharia Mecânica, fiz um MBA no Ibmec e passei pela Embraer e por startups antes de fundar a Neft.</p>
        <p>Na Neft, comecei pela comunicação em tempo real. O trabalho com WebRTC, tecnologia que permite chamadas pelo navegador, deu origem à nossa API de vídeo.</p>
        <p>Também atuo na formação de empreendedores em Belo Horizonte como vice-presidente de Capacitação da CDL Jovem BH no biênio 2025–2026.</p>
      </section>
    </main>
    <footer id="contato">
      <small>Contato</small>
      <h2>Vamos conversar?</h2>
      <a href="mailto:bernardo@neft.com.br">bernardo@neft.com.br <ArrowUpRight/></a>
      <nav><a href={linkedin}>LinkedIn ↗</a><a href={github}>GitHub ↗</a><a href="#inicio">Topo ↑</a></nav>
    </footer>
  </div>;
}
