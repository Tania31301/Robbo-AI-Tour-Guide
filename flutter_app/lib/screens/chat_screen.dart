import 'package:flutter/material.dart';
import '../services/robbo_brain.dart';

class ChatScreen extends StatefulWidget {
  const ChatScreen({super.key});

  @override
  State<ChatScreen> createState() => _ChatScreenState();
}

class _ChatScreenState extends State<ChatScreen> {
  final RobboBrain _brain = RobboBrain();
  final TextEditingController _messageController = TextEditingController();
  final ScrollController _scrollController = ScrollController();

  bool _isLoading = true;

  final List<Map<String, dynamic>> _messages = [
    {
      'text':
          'Hi! 👋 I’m Robbo.\n\nTell me what kind of place you want to visit in Berlin.\n\nFor example: history, photography, architecture, walking, or Brandenburg Gate.',
      'isUser': false,
    },
  ];

  @override
  void initState() {
    super.initState();
    _loadRobboBrain();
  }

  Future<void> _loadRobboBrain() async {
    try {
  await _brain.loadPlaces();

  print("DATABASE LOADED");
  print(_brain.places.length);

  if (!mounted) return;

  setState(() {
    _isLoading = false;
  });

} catch (error) {
  debugPrint('DATABASE ERROR: $error');

      setState(() {
        _isLoading = false;
        _messages.add({
          'text':
              'I could not load my Berlin database. Please check berlin_places.json.',
          'isUser': false,
        });
      });
    }
  }

  void _sendMessage() {
    final userMessage = _messageController.text.trim();

    if (userMessage.isEmpty) return;

    setState(() {
      _messages.add({
        'text': userMessage,
        'isUser': true,
      });
    });

    _messageController.clear();
    _scrollToBottom();

    if (_isLoading) {
      setState(() {
        _messages.add({
          'text': 'I’m still loading my travel database. Please try again.',
          'isUser': false,
        });
      });

      return;
    }

    Future.delayed(const Duration(milliseconds: 600), () {
  if (!mounted) return;

  print("STEP 1");

  final robboReply = _brain.search(userMessage);

  print("STEP 2");
  print(robboReply);

  setState(() {
    print("STEP 3");
    _messages.add({
      'text': robboReply,
      'isUser': false,
    });
  });

  print("STEP 4");

  _scrollToBottom();
});
}

  void _scrollToBottom() {
    Future.delayed(const Duration(milliseconds: 150), () {
      if (_scrollController.hasClients) {
        _scrollController.animateTo(
          _scrollController.position.maxScrollExtent,
          duration: const Duration(milliseconds: 350),
          curve: Curves.easeOut,
        );
      }
    });
  }

  @override
  void dispose() {
    _messageController.dispose();
    _scrollController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFFF2F5F8),
      appBar: AppBar(
        backgroundColor: const Color(0xFF143D59),
        foregroundColor: Colors.white,
        title: const Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              'Robbo AI',
              style: TextStyle(fontWeight: FontWeight.bold),
            ),
            Text(
              'Berlin travel assistant',
              style: TextStyle(fontSize: 12),
            ),
          ],
        ),
        actions: [
          Padding(
            padding: const EdgeInsets.only(right: 16),
            child: Icon(
              _isLoading ? Icons.sync : Icons.check_circle,
              color: _isLoading ? Colors.orange : Colors.greenAccent,
            ),
          ),
        ],
      ),
      body: Column(
        children: [
          Expanded(
            child: ListView.builder(
              controller: _scrollController,
              padding: const EdgeInsets.all(18),
              itemCount: _messages.length,
              itemBuilder: (context, index) {
                final message = _messages[index];
                final bool isUser = message['isUser'] as bool;

                return Align(
                  alignment:
                      isUser ? Alignment.centerRight : Alignment.centerLeft,
                  child: Container(
                    constraints: const BoxConstraints(maxWidth: 420),
                    margin: const EdgeInsets.only(bottom: 14),
                    padding: const EdgeInsets.symmetric(
                      horizontal: 16,
                      vertical: 13,
                    ),
                    decoration: BoxDecoration(
                      color: isUser
                          ? const Color(0xFF087F8C)
                          : Colors.white,
                      borderRadius: BorderRadius.only(
                        topLeft: const Radius.circular(18),
                        topRight: const Radius.circular(18),
                        bottomLeft: Radius.circular(isUser ? 18 : 4),
                        bottomRight: Radius.circular(isUser ? 4 : 18),
                      ),
                      boxShadow: const [
                        BoxShadow(
                          color: Color(0x18000000),
                          blurRadius: 7,
                          offset: Offset(0, 3),
                        ),
                      ],
                    ),
                    child: Text(
                      message['text'] as String,
                      style: TextStyle(
                        fontSize: 16,
                        height: 1.4,
                        color: isUser ? Colors.white : Colors.black87,
                      ),
                    ),
                  ),
                );
              },
            ),
          ),
          SafeArea(
            top: false,
            child: Container(
              padding: const EdgeInsets.all(10),
              color: Colors.white,
              child: Row(
                children: [
                  Expanded(
                    child: TextField(
                      controller: _messageController,
                      textInputAction: TextInputAction.send,
                      onSubmitted: (_) => _sendMessage(),
                      decoration: InputDecoration(
                        hintText: 'Ask for history, photography, parks...',
                        filled: true,
                        fillColor: Colors.grey.shade100,
                        border: OutlineInputBorder(
                          borderRadius: BorderRadius.circular(30),
                          borderSide: BorderSide.none,
                        ),
                      ),
                    ),
                  ),
                  const SizedBox(width: 10),
                  CircleAvatar(
                    radius: 25,
                    backgroundColor: const Color(0xFF087F8C),
                    child: IconButton(
                      onPressed: _sendMessage,
                      icon: const Icon(
                        Icons.send,
                        color: Colors.white,
                      ),
                    ),
                  ),
                ],
              ),
            ),
          ),
        ],
      ),
    );
  }
}