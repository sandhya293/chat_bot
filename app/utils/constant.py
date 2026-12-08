from langchain_community.document_loaders import DirectoryLoader, JSONLoader, NotebookLoader, PyPDFLoader, PythonLoader, TextLoader, UnstructuredURLLoader, WebBaseLoader, CSVLoader, WikipediaLoader, YoutubeLoader

TYPE_OF_DOCUMENTS = {
"text": TextLoader,
"csv": CSVLoader,  
"pdf": PyPDFLoader,
"website": WebBaseLoader,
"multiple_url": UnstructuredURLLoader,
"wiki": WikipediaLoader,
"directory": DirectoryLoader,
"jupyter": NotebookLoader,
"pyton": PythonLoader,
# "youtube": YoutubeLoader, cvrtualization
# NLP
"json": JSONLoader,
}