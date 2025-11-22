from SimpleXMLRPCServer import SimpleXMLRPCServer
import pickle

def listToPose(l):
	assert type(l) is list
	return {'x' : l[0], 'y' : l[1], 'z' : l[2], 'rx' : l[3], 'ry' : l[4], 'rz' : l[5]}

def posetoList(p):
	assert type(p) is dict
	return [p['x'], p['y'], p['z'], p['rx'], p['ry'], p['rz']]

def take_picture(get_str):
	with open('list.txt', 'wb') as f:
	    pickle.dump(get_str, f)

	test = get_str
	print(type(get_str)) 
	print(len(get_str)) 

	#print("Test string: ", get_str)
	if(get_str == "minus"):
		pose = [-0.02, 0.03, 0, 0, 0, -30]
		return listToPose(pose)
	else:
		pose = [0.02, -0.03, 0, 0, 0, 30]
		return listToPose(pose)

def test():
	with open('list.txt', 'rb') as f:
	    data = pickle.load(f)

	print(type(data)) 
	print(len(data)) 

	print(type(list(data))) 
	print(len(list(data))) 
	return list(data)


server = SimpleXMLRPCServer(("", 8080), allow_none=True)
print("Listening on port 8080...")

server.register_function(take_picture,"take_picture")
server.register_function(test,"test")

server.serve_forever()
