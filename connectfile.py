import sys
sys.path.append('C:\\Program Files\\PIPC\\AF\\PublicAssemblies\\4.0\\')
import clr
clr.AddReference('OSIsoft.AFSDK')

from OSIsoft.AF.PI import *
from OSIsoft.AF.Search import *
from OSIsoft.AF.Asset import *
from OSIsoft.AF.Data import *
from OSIsoft.AF.Time import *

error_msg = 'not_found'

class Connection:
    def __init__(self):
        self.piServer = None
    
    def connect_to_Server(self, serverName):
        piServers = PIServers()
        self.piServer = piServers[serverName]
        self.piServer.Connect(False)
    
    def get_tag_snapshot(self, tagname):
        try:
            tag = PIPoint.FindPIPoint(self.piServer, tagname)
            lastData = tag.Snapshot()
            return lastData.Value
        except:
            return error_msg

    def recorded_value(self, tagname, time):
        try:
            tag = PIPoint.FindPIPoint(self.piServer, tagname)
            time_value = tag.RecordedValue(AFTime(time), AFRetrievalMode.AtOrBefore)
            return time_value.Value
        except:
            return error_msg
    
    def average_value(self, tagname, start_time, end_time):
        try:
            tag = PIPoint.FindPIPoint(self.piServer, tagname)
            time_range = AFTimeRange(start_time, end_time)
            interpolatedData = tag.Summary(time_range, AFSummaryTypes.Average, AFCalculationBasis.TimeWeighted, AFTimestampCalculation.Auto)
            return interpolatedData[AFSummaryTypes.Average].Value
        except:
            return error_msg