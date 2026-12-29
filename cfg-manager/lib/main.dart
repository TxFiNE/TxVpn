import 'package:flutter/material.dart';

void main() => runApp(const TxCfgManagerApp());

const graphite = Color(0xFF77818C);

class TxCfgManagerApp extends StatefulWidget {
  const TxCfgManagerApp({super.key});
  @override
  State<TxCfgManagerApp> createState() => _TxCfgManagerAppState();
}

class _TxCfgManagerAppState extends State<TxCfgManagerApp> {
  ThemeMode mode = ThemeMode.system;
  @override
  Widget build(BuildContext context) => MaterialApp(
    debugShowCheckedModeBanner: false,
    title: 'TxVPN CFG Manager',
    themeMode: mode,
    theme: ThemeData(
      useMaterial3: true,
      colorScheme: ColorScheme.fromSeed(seedColor: graphite, brightness: Brightness.light),
      scaffoldBackgroundColor: const Color(0xFFF5F6F7),
      cardTheme: CardThemeData(
        elevation: 0, color: Colors.white,
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(22), side: const BorderSide(color: Color(0xFFE4E7EA))),
      ),
      inputDecorationTheme: InputDecorationTheme(
        filled: true, fillColor: const Color(0xFFF1F3F5),
        border: OutlineInputBorder(borderRadius: BorderRadius.circular(15), borderSide: BorderSide.none),
      ),
    ),
    darkTheme: ThemeData(
      useMaterial3: true,
      colorScheme: ColorScheme.fromSeed(seedColor: graphite, brightness: Brightness.dark, surface: const Color(0xFF171B1F)),
      scaffoldBackgroundColor: const Color(0xFF101316),
      cardTheme: CardThemeData(
        elevation: 0, color: const Color(0xFF1A2025),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(22), side: const BorderSide(color: Color(0xFF303840))),
      ),
      inputDecorationTheme: InputDecorationTheme(
        filled: true, fillColor: const Color(0xFF222930),
        border: OutlineInputBorder(borderRadius: BorderRadius.circular(15), borderSide: BorderSide.none),
      ),
    ),
    home: ManagerHome(mode: mode, onModeChanged: (v) => setState(() => mode = v)),
  );
}

class ManagerHome extends StatefulWidget {
  const ManagerHome({super.key, required this.mode, required this.onModeChanged});
  final ThemeMode mode;
  final ValueChanged<ThemeMode> onModeChanged;
  @override
  State<ManagerHome> createState() => _ManagerHomeState();
}

class _ManagerHomeState extends State<ManagerHome> {
  final days = TextEditingController(text: '30');
  final quota = TextEditingController(text: '50');
  final devices = TextEditingController(text: '1');

  @override
  void dispose() {
    days.dispose(); quota.dispose(); devices.dispose(); super.dispose();
  }

  int? positive(TextEditingController c) {
    final n = int.tryParse(c.text.trim());
    return n != null && n > 0 ? n : null;
  }

  void prepareRequest() {
    final d = positive(days), q = positive(quota), n = positive(devices);
    if (d == null || q == null || n == null) {
      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Enter valid positive numbers in all fields.')));
      return;
    }
    showDialog<void>(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('Manager setup required'),
        content: Text(
          'Request preview:\n\nValidity: $d days\nQuota: $q GB\nDevices: $n\n\n'
          'A signed TXcfg file cannot be created on this device alone. '
          'An authorized TxVPN server must validate the provider entitlement, '
          'enforce shared usage, and sign the config. This prototype does not '
          'collect or store account passwords.',
        ),
        actions: [TextButton(onPressed: () => Navigator.pop(context), child: const Text('Close'))],
      ),
    );
  }

  Widget numberField(String label, String suffix, TextEditingController c, IconData icon) => TextField(
    controller: c, keyboardType: TextInputType.number,
    decoration: InputDecoration(labelText: label, suffixText: suffix, prefixIcon: Icon(icon)),
  );

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(
        title: const Text('TxVPN CFG Manager', style: TextStyle(fontWeight: FontWeight.w700)),
        actions: [
          PopupMenuButton<ThemeMode>(
            tooltip: 'Appearance', initialValue: widget.mode, onSelected: widget.onModeChanged,
            itemBuilder: (context) => const [
              PopupMenuItem(value: ThemeMode.system, child: Text('System theme')),
              PopupMenuItem(value: ThemeMode.light, child: Text('Light theme')),
              PopupMenuItem(value: ThemeMode.dark, child: Text('Dark theme')),
            ],
            icon: const Icon(Icons.contrast_rounded),
          ),
          const SizedBox(width: 8),
        ],
      ),
      body: Center(
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 560),
          child: ListView(
            padding: const EdgeInsets.all(20),
            children: [
              Container(
                padding: const EdgeInsets.all(22),
                decoration: BoxDecoration(
                  borderRadius: BorderRadius.circular(24),
                  gradient: LinearGradient(
                    colors: theme.brightness == Brightness.dark
                      ? const [Color(0xFF293139), Color(0xFF171C20)]
                      : const [Color(0xFFE8ECEF), Color(0xFFF9FAFB)],
                    begin: Alignment.topLeft, end: Alignment.bottomRight,
                  ),
                ),
                child: const Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Icon(Icons.tune_rounded, size: 34),
                    SizedBox(height: 16),
                    Text('Subscription profile', style: TextStyle(fontSize: 23, fontWeight: FontWeight.w800)),
                    SizedBox(height: 6),
                    Text('Prepare a policy request for your authorized TxVPN service.'),
                  ],
                ),
              ),
              const SizedBox(height: 22),
              Card(
                child: Padding(
                  padding: const EdgeInsets.all(20),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      const Text('CONFIG LIMITS', style: TextStyle(fontSize: 12, letterSpacing: 1.4, fontWeight: FontWeight.w800)),
                      const SizedBox(height: 18),
                      numberField('Validity period', 'Days', days, Icons.calendar_month_rounded),
                      const SizedBox(height: 14),
                      numberField('Data allowance', 'GB', quota, Icons.data_usage_rounded),
                      const SizedBox(height: 14),
                      numberField('Allowed devices', 'Devices', devices, Icons.devices_rounded),
                      const SizedBox(height: 22),
                      SizedBox(
                        width: double.infinity, height: 54,
                        child: FilledButton.icon(
                          onPressed: prepareRequest,
                          icon: const Icon(Icons.file_download_outlined),
                          label: const Text('Prepare config request', style: TextStyle(fontWeight: FontWeight.w700)),
                        ),
                      ),
                    ],
                  ),
                ),
              ),
              const SizedBox(height: 16),
              const Card(
                child: Padding(
                  padding: EdgeInsets.all(18),
                  child: Row(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Icon(Icons.verified_user_outlined), SizedBox(width: 12),
                      Expanded(child: Text(
                        'Security first: account passwords must not be embedded in TXcfg files. '
                        'Real quota, device limits, expiry, and shared usage require server-side '
                        'enforcement and an authorized provider integration.',
                      )),
                    ],
                  ),
                ),
              ),
              const SizedBox(height: 22),
              Center(child: Text('TxVPN • CFG Manager prototype', style: theme.textTheme.labelSmall?.copyWith(color: theme.colorScheme.onSurfaceVariant))),
            ],
          ),
        ),
      ),
    );
  }
}
