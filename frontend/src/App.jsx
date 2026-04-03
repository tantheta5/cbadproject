import Aurora from './components/Aurora';
import BlurText from './components/BlurText';
import FileManager from './components/FileManager';
import QueryInterface from './components/QueryInterface';

function App() {
  return (
    <div className="relative w-full min-h-screen bg-[#050505] text-white selection:bg-purple-500/30 overflow-x-hidden font-sans">
      <div className="fixed inset-0 z-0">
        <Aurora colorStops={['#5227FF', '#FF29B5', '#50FFAF']} amplitude={0.8} speed={0.5} blend={0.6} />
      </div>
      
      <div className="relative z-10 flex flex-col items-center justify-start min-h-screen p-8 sm:p-12 lg:p-24 selection:bg-purple-500/30 overflow-y-auto">
        
        <header className="mb-12 text-center max-w-3xl flex flex-col items-center gap-6 mt-4">
          <div className="inline-block px-5 py-2 rounded-full bg-white/5 border border-white/10 backdrop-blur-md mb-2 text-xs font-semibold uppercase tracking-widest text-purple-300 shadow-lg shadow-purple-500/10">
            Secure Local Vector Database
          </div>
          <BlurText 
            text="PrivateBrain."
            delay={80}
            animateBy="letters"
            className="text-6xl md:text-8xl font-black tracking-tighter text-white"
          />
          <BlurText 
            text="Your intelligent, private knowledge hub. Drag and drop files below to securely embed them into your local memory."
            delay={30}
            animateBy="words"
            className="text-lg md:text-xl text-gray-300 max-w-2xl leading-relaxed font-light"
          />
        </header>

        <main className="w-full z-20 flex flex-col gap-8">
          <FileManager />
          <QueryInterface />
        </main>
      </div>
    </div>
  );
}

export default App;
