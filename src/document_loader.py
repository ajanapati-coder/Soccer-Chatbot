import os
import requests
from typing import List, Dict, Any
from bs4 import BeautifulSoup
from langchain.schema import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader, TextLoader
import pandas as pd

class SoccerDocumentLoader:
    """Load and process soccer-related documents from various sources"""
    
    def __init__(self):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
    
    def load_from_text(self, text: str) -> List[Document]:
        """Load documents from plain text"""
        return [Document(page_content=text)]
    
    def load_from_file(self, file_path: str) -> List[Document]:
        """Load documents from various file types"""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        file_extension = file_path.lower().split('.')[-1]
        
        if file_extension == 'pdf':
            loader = PyPDFLoader(file_path)
            return loader.load()
        elif file_extension in ['txt', 'md']:
            loader = TextLoader(file_path)
            return loader.load()
        elif file_extension == 'csv':
            df = pd.read_csv(file_path)
            # Convert CSV to text format
            text_content = df.to_string(index=False)
            return [Document(page_content=text_content)]
        else:
            raise ValueError(f"Unsupported file type: {file_extension}")
    
    def load_from_url(self, url: str) -> List[Document]:
        """Load documents from web URLs"""
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()
            
            # Get text content
            text = soup.get_text()
            
            # Clean up whitespace
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = ' '.join(chunk for chunk in chunks if chunk)
            
            return [Document(page_content=text, metadata={"source": url})]
            
        except Exception as e:
            raise Exception(f"Failed to load URL {url}: {str(e)}")
    
    def load_soccer_wikipedia_content(self) -> List[Document]:
        """Load soccer content from Wikipedia"""
        soccer_urls = [
            "https://en.wikipedia.org/wiki/Association_football",
            "https://en.wikipedia.org/wiki/Football",
            "https://en.wikipedia.org/wiki/FIFA_World_Cup",
            "https://en.wikipedia.org/wiki/History_of_association_football"
        ]
        
        documents = []
        for url in soccer_urls:
            try:
                docs = self.load_from_url(url)
                documents.extend(docs)
            except Exception as e:
                print(f"Warning: Failed to load {url}: {e}")
        
        return documents
    
    def load_soccer_rules(self) -> List[Document]:
        """Load official soccer rules and regulations"""
        rules_content = """
        LAWS OF THE GAME - SOCCER RULES
        
        LAW 1: THE FIELD OF PLAY
        The field of play must be rectangular and marked with lines. The two longer boundary lines are called touch lines. The two shorter lines are called goal lines. The field is divided into two halves by a halfway line, which joins the midpoints of the two touch lines.
        
        LAW 2: THE BALL
        The ball must be spherical, made of leather or other suitable material, and have a circumference of not more than 70 cm (28 ins) and not less than 68 cm (27 ins). The weight of the ball at the start of the match must not be more than 450 g (16 oz) and not less than 410 g (14 oz).
        
        LAW 3: THE PLAYERS
        A match is played by two teams, each consisting of not more than eleven players, one of whom is the goalkeeper. A match may not start if either team consists of fewer than seven players.
        
        LAW 4: THE PLAYERS' EQUIPMENT
        Players must not wear anything which is dangerous to himself or another player. The basic compulsory equipment of a player comprises a jersey or shirt, shorts, stockings, shinguards, and footwear.
        
        LAW 5: THE REFEREE
        Each match is controlled by a referee who has full authority to enforce the Laws of the Game in connection with the match to which he has been appointed.
        
        LAW 6: THE ASSISTANT REFEREES
        Two assistant referees may be appointed whose duties, subject to the decision of the referee, are to indicate when the ball has gone out of play, which side is entitled to a corner kick, goal kick, or throw-in, and when a player may be penalized for being in an offside position.
        
        LAW 7: THE DURATION OF THE MATCH
        The match lasts two equal periods of 45 minutes, unless otherwise mutually agreed upon. The half-time interval must not exceed 15 minutes.
        
        LAW 8: THE START AND RESTART OF PLAY
        At the start of the match, a coin is tossed and the team which wins the toss decides which goal it will attack in the first half of the match. The other team takes the kick-off to start the match.
        
        LAW 9: THE BALL IN AND OUT OF PLAY
        The ball is out of play when it has wholly crossed the goal line or touch line on the ground or in the air, or when play has been stopped by the referee.
        
        LAW 10: THE METHOD OF SCORING
        A goal is scored when the whole of the ball passes over the goal line, between the goalposts and under the crossbar, provided that no infringement of the Laws of the Game has been committed previously by the team scoring the goal.
        
        LAW 11: OFFSIDE
        A player is in an offside position if he is nearer to his opponents' goal line than both the ball and the second-last opponent.
        
        LAW 12: FOULS AND MISCONDUCT
        A direct free kick is awarded to the opposing team if a player commits any of the following six offences in a manner considered by the referee to be careless, reckless, or using excessive force: kicks or attempts to kick an opponent, trips or attempts to trip an opponent, jumps at an opponent, charges an opponent, strikes or attempts to strike an opponent, or pushes an opponent.
        
        LAW 13: FREE KICKS
        Free kicks are either direct or indirect. For both direct and indirect free kicks, the ball must be stationary when the kick is taken and the kicker must not touch the ball again until it has touched another player.
        
        LAW 14: THE PENALTY KICK
        A penalty kick is awarded against a team which commits one of the ten offences for which a direct free kick is awarded, inside its own penalty area and while the ball is in play.
        
        LAW 15: THE THROW-IN
        When the ball has wholly crossed the touch line on the ground or in the air, it is put back into play by a throw-in taken by a player of the team whose players did not last touch the ball before it crossed the touch line.
        
        LAW 16: THE GOAL KICK
        A goal kick is awarded when the whole of the ball passes over the goal line, either on the ground or in the air, having last touched a player of the attacking team, and a goal is not scored.
        
        LAW 17: THE CORNER KICK
        A corner kick is awarded when the whole of the ball passes over the goal line, either on the ground or in the air, having last touched a player of the defending team, and a goal is not scored.
        """
        
        return [Document(page_content=rules_content, metadata={"source": "Official Soccer Rules"})]
    
    def load_additional_soccer_data(self) -> List[Document]:
        """Load additional soccer knowledge from the data file"""
        try:
            data_file = os.path.join(os.path.dirname(__file__), '..', 'data', 'sample_soccer_data.txt')
            if os.path.exists(data_file):
                with open(data_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                return [Document(page_content=content, metadata={"source": "Additional Soccer Data"})]
            else:
                return []
        except Exception as e:
            print(f"Warning: Could not load additional soccer data: {e}")
            return []
    
    def split_documents(self, documents: List[Document]) -> List[Document]:
        """Split documents into smaller chunks"""
        return self.text_splitter.split_documents(documents)
    
    def load_all_soccer_content(self) -> List[Document]:
        """Load all available soccer content"""
        documents = []
        
        # Load built-in soccer knowledge
        documents.extend(self.load_soccer_rules())
        
        # Load additional soccer data
        documents.extend(self.load_additional_soccer_data())
        
        # Try to load from Wikipedia (optional)
        try:
            documents.extend(self.load_soccer_wikipedia_content())
        except Exception as e:
            print(f"Warning: Could not load Wikipedia content: {e}")
        
        return documents

if __name__ == "__main__":
    # Test the document loader
    loader = SoccerDocumentLoader()
    docs = loader.load_all_soccer_content()
    print(f"Loaded {len(docs)} documents")
    
    # Split documents
    splits = loader.split_documents(docs)
    print(f"Split into {len(splits)} chunks")
