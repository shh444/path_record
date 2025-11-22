from SimpleXMLRPCServer import SimpleXMLRPCServer
import pickle

def save_datas(datas):
	with open('data.txt', 'wb') as f:
	    pickle.dump(datas, f)


def get_datas():
	with open('data.txt', 'rb') as f:
	    data = pickle.load(f)

	return data


server = SimpleXMLRPCServer(("", 8080), allow_none=True)
print("Listening on port 8080...")

server.register_function(save_datas,"save_datas")
server.register_function(get_datas,"get_datas")

server.serve_forever()
