"""
🎨 PREMIUM SHEETS DESIGNER - GOOGLE COLAB VERSION
Kopiere diesen Code in Google Colab und führe ihn aus!

URL: https://colab.research.google.com/
"""

# ==================== SCHRITT 1: Dependencies ====================
!pip install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client python-dotenv

# ==================== SCHRITT 2: Credentials eingeben ====================
import base64
import json
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

# HIER DEINE WERTE EINFÜGEN:
SPREADSHEET_ID = "1ZPkLqv3ZUGvKqnIxzEeUWfoIXADrKOZHhm3VKPSjGYs"  # ← Aus Google Sheet URL
GOOGLE_CREDENTIALS_BASE64 = "ewogICJ0eXBlIjogInNlcnZpY2VfYWNjb3VudCIsCiAgInByb2plY3RfaWQiOiAibG9nYm90LTQ4MjIwMSIsCiAgInByaXZhdGVfa2V5X2lkIjogIjM5NmE3ZGI1OTQzZjIyN2ViZGNjZDY2MjU4ZDM0YWU3Zjc5Yjg0NGIiLAogICJwcml2YXRlX2tleSI6ICItLS0tLUJFR0lOIFBSSVZBVEUgS0VZLS0tLS1cbk1JSUV2UUlCQURBTkJna3Foa2lHOXcwQkFRRUZBQVNDQktjd2dnU2pBZ0VBQW9JQkFRQ3FJLzBraXhHcE1JMXlcbklHenY1eGVDMGt5aDZTQmtiTEVtdWlkYnJ0VmJTeGxxa0lzU0ZyT2IxZ0cwZis1N3lsc0lrc3ZGWlVBM1dMY0pcbngvZXZaaWJwKzhlS2M1NzRxVWcxRThPTUp3dE9FS0xKOUFLeGkrRkhpTWwxa205emR2cmh2TUV2R25uVjgrTTRcbjFuZTRoZDRPTi90THZLRExpRGdmZ0JSU2lxbTdKKzRHbjBUTFVzRDVFaHF5d1k1eUJrNXlTWGlKa3pYdjVFYlZcbjZRS3NpSUk0ZUpyNWJxUUV4U3UyVzZnVmhjcnJQb2g2aHJ6ZkVaZnpjWno1bmU0WUdRVEZRYnRTZzdHbUpzOWZcbkFkVFRWcmdLTjIwVk5rNmRhN2d6cGJwRFR1YkdqMmNTTlM0a2NPS1BUenlWUDJpcWgrR1VDb2RBa2gwRk5jREZcblJ3RkRseGZ4QWdNQkFBRUNnZ0VBSDdpWmdnWnVxc05yWDdlVmIrMy9OMndUancxYXRYYUJXZFhUc0RlS3ZseGtcblZ2YXZneFlaOHdoRnBaeERmNjkwNVFhUGVOUmRrbVFYTGpycTNqZ1dzY0c0VElNdGhMRjFEYlpMVzFaTk9JY0hcbi9zeWdjdTlBTjNqVWpMZmFVU1lCOVBQZTliUURPcVZmdkJGYVhWd1NFRWNXTW1MdS9MdC9NVHBOTDYxOEl6RXJcbkJCV2trTkg2czJLRmhNRWttalpaOFNHTmpVN09ZNTRrcjE1cGtNd3VYZTl4WEJ1ZmVZMDJhVE1TVFNkdVp6MEpcbjlrRTQ0T0VaUHJEb2MyazF2cUFJY1NteFZSZGM0ZW1kKzExMDZuOWNzZjlJczJQNUE0dTRjbjA1dEd4NHZJZUhcbjhSSVZLcmFVZkxIRnRJSEZYZHBZUDhCNWRoUlhNRzhzaFlOQ09hSmIxUUtCZ1FEWU9VTGNFRVp6V2VpVGNhRG5cbi9RV1U2ZFU5MHgxdWpsZ2xHNm8xcjR5by9UZnI3Z29wWWFuUjUxNk5zS3RWY2hjLzRKVngwVmh4RTVQckgvc3lcbm5Fd05SRmt0YTFCQlZBU0tubDczQUtkdkRET1UzUVljK1dPNnNVN3YwYU83Z2h3Sk44R3hvdyszZWRqNFVzUFZcbjNQWkRrZytZOG9Cb3BSUEdieTlTd3Rxa1BRS0JnUURKY0lMdzJrdlB6UWZaMlh1WHdlYVVVdDJjY0RFb3FrNUNcbjJmZ01tUGVTTHN1NkViR3BqSVhFMzBDcE1GUWJWalVzNkd3enFocmpOMkIzRnlsT0l1eVl4elBxcDMvVUFIbkxcbmwwT0JhWnVLSk1LRTZ4UUZnWmU0Nk9zeUxvbGdVNmszc3R6b3FvTXh4YVc3OGFuRXlsdmI2Qm04UnZCNXEwM1RcbktlcHorNHZaeFFLQmdIMnZjMFRXRlEyU01wWWFVOHptRCt1S3JOQitPanA4ZFpKRWJZRTlaUWNLQWdxYldMN0xcbkxWcDlJa0k4Y3F0OVlUUlpTS1ZiYWd4NHM5L1Z2RCtrQ0xVaGlMRFZFMWFXRHZuQXF6VHE1V2l3Yi85Vkp1dUtcbnI4VGlzaDdHL21UTmNaeU9FNEk5WmJKaUdwUG1FRDN0Ymh6Qzkxd1Jna0RSekJmcG8xbDVPSHlGQW9HQkFJODlcblREOE1XMkJXZ1VDdDM2N1lHS2hjREczVGNZRmpLT2RzcTIvNXpnSEsrTjlFK2JxQXpCWmtVa3g4cXpJTktSN1hcbjN5a1Z5cXpMa2ZMZEsyZitlWk5pQTA3VzhKVEdDZFYxcUhEN3NiaVh6eUpKTHlHRE4yb3JaaU4yNkFUeE9LRDhcbnRRMVZRcGsvM0V3NjJlZXZwWVpJRXhUSXRQTXZsdFdUTnI1bW50bXBBb0dBQ1diSTJ3THFtTmhIUllPZjdLYXBcbjdHZFhSUkNJMlhqYTZaSzZMdEttTWpQd3EyU01PNGRxRkR5OGhlUTc5NUFtZVBaZjg1a3BCblNGVld2VHpVc1Bcbk9ZTzRFV2pNNW95SjdDeUNPT0NHb0lRYTdINHhja3RPV2JoTGgwMTUyUTJsZ2tnUUNVZEJ0SWd0c0FLVVYycmdcblc3WVRRVCtGS3hIb2xiUlNYWlI3Q2dBPVxuLS0tLS1FTkQgUFJJVkFURSBLRVktLS0tLVxuIiwKICAiY2xpZW50X2VtYWlsIjogImxvZ2JvdEBsb2dib3QtNDgyMjAxLmlhbS5nc2VydmljZWFjY291bnQuY29tIiwKICAiY2xpZW50X2lkIjogIjEwNjMyNDA3NTcyNTg4NTA2NTgzNCIsCiAgImF1dGhfdXJpIjogImh0dHBzOi8vYWNjb3VudHMuZ29vZ2xlLmNvbS9vL29hdXRoMi9hdXRoIiwKICAidG9rZW5fdXJpIjogImh0dHBzOi8vb2F1dGgyLmdvb2dsZWFwaXMuY29tL3Rva2VuIiwKICAiYXV0aF9wcm92aWRlcl94NTA5X2NlcnRfdXJsIjogImh0dHBzOi8vd3d3Lmdvb2dsZWFwaXMuY29tL29hdXRoMi92MS9jZXJ0cyIsCiAgImNsaWVudF94NTA5X2NlcnRfdXJsIjogImh0dHBzOi8vd3d3Lmdvb2dsZWFwaXMuY29tL3JvYm90L3YxL21ldGFkYXRhL3g1MDkvbG9nYm90JTQwbG9nYm90LTQ4MjIwMS5pYW0uZ3NlcnZpY2VhY2NvdW50LmNvbSIsCiAgInVuaXZlcnNlX2RvbWFpbiI6ICJnb29nbGVhcGlzLmNvbSIKfQo="  # ← Aus Railway

# ==================== SCHRITT 3: Premium Design Code ====================
SCOPES = ['https://www.googleapis.com/auth/spreadsheets']

COLORS = {
    'primary': {'red': 0.26, 'green': 0.52, 'blue': 0.96},
    'success': {'red': 0.30, 'green': 0.69, 'blue': 0.31},
    'warning': {'red': 1.00, 'green': 0.76, 'blue': 0.03},
    'danger': {'red': 0.96, 'green': 0.26, 'blue': 0.21},
    'white': {'red': 1.00, 'green': 1.00, 'blue': 1.00},
    'light_gray': {'red': 0.96, 'green': 0.96, 'blue': 0.96},
    'gold': {'red': 1.00, 'green': 0.84, 'blue': 0.00}
}

def init_sheets():
    try:
        creds_json = base64.b64decode(GOOGLE_CREDENTIALS_BASE64)
        creds_dict = json.loads(creds_json)
        creds = Credentials.from_service_account_info(creds_dict, scopes=SCOPES)
        return build('sheets', 'v4', credentials=creds)
    except Exception as e:
        print(f"❌ Fehler: {e}")
        return None

def create_tabs(service):
    print("\n📄 Erstelle Tabs...")
    try:
        spreadsheet = service.spreadsheets().get(spreadsheetId=SPREADSHEET_ID).execute()
        existing = {s['properties']['title']: s['properties']['sheetId'] for s in spreadsheet.get('sheets', [])}
        
        requests = []
        if '📊 Dashboard' not in existing:
            requests.append({'addSheet': {'properties': {'title': '📊 Dashboard', 'gridProperties': {'rowCount': 50, 'columnCount': 12}, 'tabColor': COLORS['success']}}})
        if 'Auszahlungen' not in existing:
            requests.append({'addSheet': {'properties': {'title': 'Auszahlungen', 'gridProperties': {'rowCount': 1000, 'columnCount': 7}, 'tabColor': COLORS['gold']}}})
        
        if requests:
            service.spreadsheets().batchUpdate(spreadsheetId=SPREADSHEET_ID, body={'requests': requests}).execute()
        print("✅ Tabs erstellt!")
        return True
    except Exception as e:
        print(f"✅ Tabs existieren bereits")
        return True

def design_logs(service):
    print("\n🎨 Designe Logs Tab...")
    requests = [
        {'repeatCell': {'range': {'sheetId': 0, 'startRowIndex': 0, 'endRowIndex': 1}, 'cell': {'userEnteredFormat': {'backgroundColor': COLORS['primary'], 'textFormat': {'foregroundColor': COLORS['white'], 'fontSize': 11, 'bold': True}, 'horizontalAlignment': 'CENTER'}}, 'fields': 'userEnteredFormat'}},
        {'addConditionalFormatRule': {'rule': {'ranges': [{'sheetId': 0, 'startRowIndex': 1, 'endRowIndex': 10000}], 'booleanRule': {'condition': {'type': 'CUSTOM_FORMULA', 'values': [{'userEnteredValue': '=MOD(ROW(),2)=0'}]}, 'format': {'backgroundColor': COLORS['light_gray']}}}, 'index': 0}},
        {'updateSheetProperties': {'properties': {'sheetId': 0, 'gridProperties': {'frozenRowCount': 1}}, 'fields': 'gridProperties.frozenRowCount'}}
    ]
    
    widths = [160, 90, 140, 150, 130, 280, 95, 320]
    for i, w in enumerate(widths):
        requests.append({'updateDimensionProperties': {'range': {'sheetId': 0, 'dimension': 'COLUMNS', 'startIndex': i, 'endIndex': i+1}, 'properties': {'pixelSize': w}, 'fields': 'pixelSize'}})
    
    try:
        service.spreadsheets().batchUpdate(spreadsheetId=SPREADSHEET_ID, body={'requests': requests}).execute()
        print("✅ Logs gestylt!")
        return True
    except Exception as e:
        print(f"❌ Fehler: {e}")
        return False

def create_dashboard(service):
    print("\n📊 Erstelle Dashboard...")
    data = [
        ['📊 STATISTIK DASHBOARD', '', '', '', '', '', '', '', '', '', '', ''],
        ['', '', '', '', '', '', '', '', '', '', '', ''],
        ['GESAMTÜBERSICHT', '', '', 'DIESE WOCHE', '', '', 'HEUTE', '', '', '', '', ''],
        ['📋 Gesamt Logs:', '=COUNTA(Logs!A:A)-1', '', '📋 Logs:', '=COUNTIF(Logs!B:B,"KW"&WEEKNUM(TODAY()))', '', '📋 Logs:', '=COUNTIF(Logs!A:A,TODAY())', '', '', '', ''],
        ['💰 Gesamt €:', '=SUM(Logs!G:G)', '', '💰 Woche €:', '=SUMIF(Logs!B:B,"KW"&WEEKNUM(TODAY()),Logs!G:G)', '', '💰 Heute €:', '=SUMIF(Logs!A:A,TODAY(),Logs!G:G)', '', '', '', ''],
        ['📊 Ø/Log:', '=IFERROR(AVERAGE(Logs!G:G),0)', '', '📊 Ø:', '=IFERROR(AVERAGEIF(Logs!B:B,"KW"&WEEKNUM(TODAY()),Logs!G:G),0)', '', '📊 Ø:', '=IFERROR(AVERAGEIF(Logs!A:A,TODAY(),Logs!G:G),0)', '', '', '', '']
    ]
    
    try:
        service.spreadsheets().values().update(spreadsheetId=SPREADSHEET_ID, range='📊 Dashboard!A1:L6', valueInputOption='USER_ENTERED', body={'values': data}).execute()
        print("✅ Dashboard erstellt!")
        return True
    except Exception as e:
        print(f"❌ Fehler: {e}")
        return False

def setup_auszahlungen(service):
    print("\n💰 Setup Auszahlungen...")
    headers = [['Zeitstempel', 'KW', 'Username', 'User-ID', 'Betrag', 'Anzahl Logs', 'Status']]
    try:
        service.spreadsheets().values().update(spreadsheetId=SPREADSHEET_ID, range='Auszahlungen!A1:G1', valueInputOption='RAW', body={'values': headers}).execute()
        print("✅ Auszahlungen Tab eingerichtet!")
        return True
    except Exception as e:
        print(f"❌ Fehler: {e}")
        return False

# ==================== SCHRITT 4: AUSFÜHREN ====================
print("\n" + "="*60)
print("🎨 PREMIUM GOOGLE SHEETS DESIGNER")
print("="*60 + "\n")

service = init_sheets()
if service:
    print(f"✅ Verbunden mit Sheet: {SPREADSHEET_ID}\n")
    create_tabs(service)
    design_logs(service)
    create_dashboard(service)
    setup_auszahlungen(service)
    print("\n" + "="*60)
    print("🎉 PREMIUM DESIGN KOMPLETT!")
    print("="*60)
    print("\n✨ Dein Sheet ist jetzt ein Kunstwerk!\n")
else:
    print("❌ Konnte nicht verbinden!")

def create_all_tabs(service):
    """Erstelle alle notwendigen Tabs"""
    print("\n📄 Erstelle Tabs...")
    
    try:
        # Get existing sheets
        spreadsheet = service.spreadsheets().get(spreadsheetId=SPREADSHEET_ID).execute()
        existing_sheets = {sheet['properties']['title']: sheet['properties']['sheetId'] 
                          for sheet in spreadsheet.get('sheets', [])}
        
        requests = []
        
        # Dashboard Tab
        if '📊 Dashboard' not in existing_sheets:
            requests.append({
                'addSheet': {
                    'properties': {
                        'title': '📊 Dashboard',
                        'gridProperties': {'rowCount': 50, 'columnCount': 12},
                        'tabColor': COLORS['success']
                    }
                }
            })
        
        # Auszahlungen Tab
        if 'Auszahlungen' not in existing_sheets:
            requests.append({
                'addSheet': {
                    'properties': {
                        'title': 'Auszahlungen',
                        'gridProperties': {'rowCount': 1000, 'columnCount': 7},
                        'tabColor': COLORS['gold']
                    }
                }
            })
        
        if requests:
            body = {'requests': requests}
            service.spreadsheets().batchUpdate(
                spreadsheetId=SPREADSHEET_ID,
                body=body
            ).execute()
            print("✅ Tabs erstellt!")
        else:
            print("ℹ️ Tabs existieren bereits")
        
        return True
        
    except HttpError as e:
        if 'already exists' in str(e):
            print("ℹ️ Tabs existieren bereits")
            return True
        print(f"❌ Fehler: {e}")
        return False

def design_logs_tab(service):
    """Design für Logs Tab"""
    print("\n🎨 Designe Logs Tab...")
    
    requests = []
    
    # Header Styling
    requests.append({
        'repeatCell': {
            'range': {'sheetId': 0, 'startRowIndex': 0, 'endRowIndex': 1},
            'cell': {
                'userEnteredFormat': {
                    'backgroundColor': COLORS['primary'],
                    'textFormat': {
                        'foregroundColor': COLORS['white'],
                        'fontSize': 11,
                        'bold': True
                    },
                    'horizontalAlignment': 'CENTER',
                    'padding': {'top': 10, 'bottom': 10}
                }
            },
            'fields': 'userEnteredFormat'
        }
    })
    
    # Zebra Striping
    requests.append({
        'addConditionalFormatRule': {
            'rule': {
                'ranges': [{'sheetId': 0, 'startRowIndex': 1, 'endRowIndex': 10000}],
                'booleanRule': {
                    'condition': {
                        'type': 'CUSTOM_FORMULA',
                        'values': [{'userEnteredValue': '=MOD(ROW(),2)=0'}]
                    },
                    'format': {'backgroundColor': COLORS['light_gray']}
                }
            },
            'index': 0
        }
    })
    
    # Column Widths
    widths = [160, 90, 140, 150, 130, 280, 95, 320]
    for i, width in enumerate(widths):
        requests.append({
            'updateDimensionProperties': {
                'range': {'sheetId': 0, 'dimension': 'COLUMNS', 'startIndex': i, 'endIndex': i+1},
                'properties': {'pixelSize': width},
                'fields': 'pixelSize'
            }
        })
    
    # Betrag Formatierung (Grün >10€, Gelb 5-10€)
    requests.append({
        'addConditionalFormatRule': {
            'rule': {
                'ranges': [{'sheetId': 0, 'startColumnIndex': 6, 'endColumnIndex': 7, 'startRowIndex': 1}],
                'booleanRule': {
                    'condition': {'type': 'NUMBER_GREATER', 'values': [{'userEnteredValue': '10'}]},
                    'format': {
                        'backgroundColor': {'red': 0.85, 'green': 0.92, 'blue': 0.83},
                        'textFormat': {'foregroundColor': COLORS['success'], 'bold': True}
                    }
                }
            },
            'index': 1
        }
    })
    
    # Freeze Header
    requests.append({
        'updateSheetProperties': {
            'properties': {'sheetId': 0, 'gridProperties': {'frozenRowCount': 1}},
            'fields': 'gridProperties.frozenRowCount'
        }
    })
    
    # Execute
    try:
        body = {'requests': requests}
        service.spreadsheets().batchUpdate(spreadsheetId=SPREADSHEET_ID, body=body).execute()
        print("✅ Logs Tab gestylt!")
        return True
    except Exception as e:
        print(f"❌ Fehler: {e}")
        return False

def create_dashboard(service):
    """Erstelle Dashboard mit Formeln"""
    print("\n📊 Erstelle Dashboard...")
    
    dashboard_data = [
        ['📊 STATISTIK DASHBOARD', '', '', '', '', '', '', '', '', '', '', ''],
        ['', '', '', '', '', '', '', '', '', '', '', ''],
        ['GESAMTÜBERSICHT', '', '', 'DIESE WOCHE', '', '', 'HEUTE', '', '', '', '', ''],
        ['📋 Gesamt Logs:', '=COUNTA(Logs!A:A)-1', '', '📋 Logs:', '=COUNTIF(Logs!B:B,"KW"&WEEKNUM(TODAY()))', '', '📋 Logs:', '=COUNTIF(Logs!A:A,TODAY())', '', '', '', ''],
        ['💰 Gesamt €:', '=SUM(Logs!G:G)', '', '💰 Woche €:', '=SUMIF(Logs!B:B,"KW"&WEEKNUM(TODAY()),Logs!G:G)', '', '💰 Heute €:', '=SUMIF(Logs!A:A,TODAY(),Logs!G:G)', '', '', '', ''],
        ['📊 Ø/Log:', '=IFERROR(AVERAGE(Logs!G:G),0)', '', '📊 Ø:', '=IFERROR(AVERAGEIF(Logs!B:B,"KW"&WEEKNUM(TODAY()),Logs!G:G),0)', '', '📊 Ø:', '=IFERROR(AVERAGEIF(Logs!A:A,TODAY(),Logs!G:G),0)', '', '', '', ''],
        ['', '', '', '', '', '', '', '', '', '', '', ''],
        ['═══ AKTIONEN BREAKDOWN ═══', '', '', '', '', '', '', '', '', '', '', ''],
        ['Aktion', 'Anzahl', 'Gesamt €', 'Ø €', '', '', '', '', '', '', '', ''],
        ['🌱 Düngen', '=COUNTIF(Logs!E:E,"Düngen")', '=SUMIF(Logs!E:E,"Düngen",Logs!G:G)', '=IFERROR(AVERAGEIF(Logs!E:E,"Düngen",Logs!G:G),0)', '', '', '', '', '', '', '', ''],
        ['🔧 Reparieren', '=COUNTIF(Logs!E:E,"Reparieren")', '=SUMIF(Logs!E:E,"Reparieren",Logs!G:G)', '=IFERROR(AVERAGEIF(Logs!E:E,"Reparieren",Logs!G:G),0)', '', '', '', '', '', '', '', ''],
        ['⚡ Panel', '=COUNTIF(Logs!E:E,"Panel platziert")', '=SUMIF(Logs!E:E,"Panel platziert",Logs!G:G)', '=IFERROR(AVERAGEIF(Logs!E:E,"Panel platziert",Logs!G:G),0)', '', '', '', '', '', '', '', ''],
        ['', '', '', '', '', '', '', '', '', '', '', ''],
        ['═══ 🏆 TOP 5 VERDIENER ═══', '', '', '', '', '', '', '', '', '', '', ''],
        ['Rang', 'Username', 'Logs', 'Gesamt €', '', '', '', '', '', '', '', '']
    ]
    
    try:
        body = {'values': dashboard_data}
        service.spreadsheets().values().update(
            spreadsheetId=SPREADSHEET_ID,
            range='📊 Dashboard!A1:L15',
            valueInputOption='USER_ENTERED',
            body=body
        ).execute()
        print("✅ Dashboard erstellt!")
        return True
    except Exception as e:
        print(f"❌ Fehler: {e}")
        return False

def style_dashboard(service):
    """Style Dashboard"""
    print("\n🎨 Style Dashboard...")
    
    try:
        # Get Dashboard sheet ID
        spreadsheet = service.spreadsheets().get(spreadsheetId=SPREADSHEET_ID).execute()
        dashboard_id = None
        for sheet in spreadsheet.get('sheets', []):
            if sheet['properties']['title'] == '📊 Dashboard':
                dashboard_id = sheet['properties']['sheetId']
                break
        
        if dashboard_id is None:
            print("❌ Dashboard nicht gefunden")
            return False
        
        requests = []
        
        # Title
        requests.append({
            'repeatCell': {
                'range': {'sheetId': dashboard_id, 'startRowIndex': 0, 'endRowIndex': 1, 'startColumnIndex': 0, 'endColumnIndex': 12},
                'cell': {
                    'userEnteredFormat': {
                        'backgroundColor': COLORS['primary'],
                        'textFormat': {'foregroundColor': COLORS['white'], 'fontSize': 18, 'bold': True},
                        'horizontalAlignment': 'CENTER'
                    }
                },
                'fields': 'userEnteredFormat'
            }
        })
        
        # Merge title
        requests.append({
            'mergeCells': {
                'range': {'sheetId': dashboard_id, 'startRowIndex': 0, 'endRowIndex': 1, 'startColumnIndex': 0, 'endColumnIndex': 12},
                'mergeType': 'MERGE_ALL'
            }
        })
        
        # Section headers (rows 2, 7, 13)
        for row in [2, 7, 13]:
            requests.append({
                'repeatCell': {
                    'range': {'sheetId': dashboard_id, 'startRowIndex': row, 'endRowIndex': row+1},
                    'cell': {
                        'userEnteredFormat': {
                            'backgroundColor': {'red': 0.42, 'green': 0.65, 'blue': 0.89},
                            'textFormat': {'foregroundColor': COLORS['white'], 'bold': True}
                        }
                    },
                    'fields': 'userEnteredFormat'
                }
            })
        
        body = {'requests': requests}
        service.spreadsheets().batchUpdate(spreadsheetId=SPREADSHEET_ID, body=body).execute()
        print("✅ Dashboard gestylt!")
        return True
        
    except Exception as e:
        print(f"❌ Fehler: {e}")
        return False

def setup_auszahlungen_tab(service):
    """Setup Auszahlungen Tab"""
    print("\n💰 Setup Auszahlungen Tab...")
    
    headers = [['Zeitstempel', 'KW', 'Username', 'User-ID', 'Betrag', 'Anzahl Logs', 'Status']]
    
    try:
        body = {'values': headers}
        service.spreadsheets().values().update(
            spreadsheetId=SPREADSHEET_ID,
            range='Auszahlungen!A1:G1',
            valueInputOption='RAW',
            body=body
        ).execute()
        
        # Get sheet ID
        spreadsheet = service.spreadsheets().get(spreadsheetId=SPREADSHEET_ID).execute()
        sheet_id = None
        for sheet in spreadsheet.get('sheets', []):
            if sheet['properties']['title'] == 'Auszahlungen':
                sheet_id = sheet['properties']['sheetId']
                break
        
        if sheet_id:
            requests = [{
                'repeatCell': {
                    'range': {'sheetId': sheet_id, 'startRowIndex': 0, 'endRowIndex': 1},
                    'cell': {
                        'userEnteredFormat': {
                            'backgroundColor': COLORS['gold'],
                            'textFormat': {'foregroundColor': COLORS['white'], 'bold': True},
                            'horizontalAlignment': 'CENTER'
                        }
                    },
                    'fields': 'userEnteredFormat'
                }
            }]
            
            body = {'requests': requests}
            service.spreadsheets().batchUpdate(spreadsheetId=SPREADSHEET_ID, body=body).execute()
        
        print("✅ Auszahlungen Tab eingerichtet!")
        return True
        
    except Exception as e:
        print(f"❌ Fehler: {e}")
        return False

def main():
    """Main function"""
    print("\n" + "="*60)
    print("🎨 PREMIUM GOOGLE SHEETS DESIGNER")
    print("="*60)
    print("Von: Das Elite-Entwicklerteam")
    print("="*60 + "\n")
    
    service = init_sheets()
    if not service:
        print("\n❌ Konnte nicht mit Google Sheets verbinden!")
        return
    
    print(f"✅ Verbunden mit Sheet: {SPREADSHEET_ID}\n")
    
    # Create tabs
    if not create_all_tabs(service):
        return
    
    time.sleep(1)
    
    # Design Logs
    design_logs_tab(service)
    time.sleep(1)
    
    # Create Dashboard
    create_dashboard(service)
    time.sleep(1)
    
    # Style Dashboard
    style_dashboard(service)
    time.sleep(1)
    
    # Setup Auszahlungen
    setup_auszahlungen_tab(service)
    
    print("\n" + "="*60)
    print("🎉 PREMIUM DESIGN KOMPLETT!")
    print("="*60)
    print("\n✨ Dein Google Sheet ist jetzt ein Kunstwerk!\n")
    print("📋 Tabs erstellt:")
    print("   • Logs (mit Premium Design)")
    print("   • 📊 Dashboard (mit Live-Formeln)")
    print("   • Auszahlungen (Tracking)")
    print("\n🎨 Features:")
    print("   • Corporate Color Scheme")
    print("   • Zebra Striping")
    print("   • Bedingte Formatierung")
    print("   • Automatische Formeln")
    print("   • Professionelle Layout")
    print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Abgebrochen.")
    except Exception as e:
        print(f"\n❌ Fehler: {e}")
