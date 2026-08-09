import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

void main() {
  runApp(const AssetTestApp());
}

class AssetTestApp extends StatefulWidget {
  const AssetTestApp({super.key});

  @override
  State<AssetTestApp> createState() => _AssetTestAppState();
}

class _AssetTestAppState extends State<AssetTestApp> {
  String result = 'Testing JSON access...';

  @override
  void initState() {
    super.initState();
    testAsset();
  }

  Future<void> testAsset() async {
    try {
      final jsonText = await rootBundle.loadString(
        'assets/data/berlin_places.json',
      );

      debugPrint('JSON SUCCESS: $jsonText');

      setState(() {
        result = 'SUCCESS\n\n$jsonText';
      });
    } catch (error) {
      debugPrint('JSON ERROR: $error');

      setState(() {
        result = 'ERROR\n\n$error';
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      home: Scaffold(
        appBar: AppBar(title: const Text('Asset Test')),
        body: Center(
          child: Padding(
            padding: const EdgeInsets.all(24),
            child: SelectableText(
              result,
              textAlign: TextAlign.center,
            ),
          ),
        ),
      ),
    );
  }
}