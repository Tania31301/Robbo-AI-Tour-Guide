import 'package:flutter/material.dart';
import 'screens/home_screen.dart';

void main() {
  runApp(const RobboApp());
}

class RobboApp extends StatelessWidget {
  const RobboApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Robbo AI',
      theme: ThemeData(
        useMaterial3: true,
        fontFamily: 'Arial',
        colorScheme: ColorScheme.fromSeed(
          seedColor: const Color(0xFF087F8C),
        ),
      ),
      home: const HomeScreen(),
    );
  }
}